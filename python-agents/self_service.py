"""Reply post-processing hook shared by both orchestrators."""


def maybe_add_nudge(query, response, agent):
    # No patient portal is implemented. Do not advertise an unavailable service.
    return response
