import warnings

# Suppress upstream DeprecationWarning triggered by pydantic_core/fastapi
# message: "general_plain_validator_function is deprecated, use with_info_plain_validator_function"
warnings.filterwarnings(
    "ignore",
    message=r".*general_plain_validator_function.*",
    category=DeprecationWarning,
)
