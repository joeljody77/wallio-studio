"""Static Wallio Studio LLM tools. Never access a home, file or network."""
from homeassistant.helpers import llm

DOMAIN = "wallio_studio"
TOOL = "pulse_artwork_requirements"
PROMPT = (
    "For Wallio Studio Energy Pulse house artwork, get the requirements before "
    "creating the two images. This tool takes no input and cannot deliver artwork. "
    "The user can drag or paste the finished pair into Wallio Studio for review."
)

# Kept byte-for-byte in sync with the public, instructions-only Wallio connector.
REQUIREMENTS = (
    "Ask the user to crop out addresses, faces, plates and neighbours before sharing a "
    "reference with their chosen image generator. For Wallio Studio Energy Pulse create two "
    "separate transparent landscape still PNG cutouts, ideally 1536 × 1024. Preserve the "
    "actual architecture in a refined 3D miniature with a narrow garden base, centred with "
    "small clear margins. Render Day.png first, then relight that same image for Night.png "
    "with identical framing, viewpoint, scale and geometry. No sky, street, people, "
    "address, labels, UI, power lines or text. No collage. Up to 8 MiB, 4096 pixels per "
    "side and 8 megapixels each. Never request an original photo, key, local address, "
    "credentials, invite or pairing QR for this connector."
)


class PulseRequirements(llm.Tool):
    """Only return the generic brief. Never request a photo or a destination."""

    integration = DOMAIN
    name = TOOL
    title = "Wallio Energy Pulse artwork requirements"
    description = (
        "Get the privacy guidance, framing and image limits for matching daytime "
        "and nighttime Wallio Energy Pulse house artwork. Takes no arguments."
    )
    annotations = llm.ToolAnnotations(
        read_only=True, destructive=False, idempotent=True, open_world=False
    )

    async def async_call(self, hass, tool_input, llm_context):
        # HA can forward raw arguments even for a tool declaring an empty schema.
        if tool_input.tool_name != TOOL or tool_input.tool_args != {}:
            return llm.ToolResult(data={"error": "No arguments accepted."}, error=True)
        return llm.ToolResult(data={"instructions": REQUIREMENTS})


class StudioAPI(llm.API):
    """An independently selectable tool set for Home Assistant AI clients."""

    async def async_get_api_instance(self, llm_context):
        return llm.APIInstance(
            api=self,
            api_prompt=PROMPT,
            llm_context=llm_context,
            tools=[PulseRequirements()],
        )


def register(hass):
    """Only expose the tool to an authenticated administrator."""
    return llm.async_register_api(
        hass, StudioAPI(hass=hass, id=DOMAIN, name="Wallio Studio", requires_admin=True)
    )


async def get_requirements(hass, context):
    """Use the same registered tool for the sidebar, with a fixed request."""
    client = llm.LLMContext(
        platform=DOMAIN, context=context, language="*", assistant="conversation",
        device_id=None,
    )
    api = await llm.async_get_api(hass, DOMAIN, client)
    result = await api.async_call_tool(llm.ToolInput(tool_name=TOOL, tool_args={}))
    return result.data
