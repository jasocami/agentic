from datetime import datetime
from typing import Annotated

from pydantic import PlainSerializer, StringConstraints

# A short name. The column is `String(32)`.
Name = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=32)]

FormattedDatetime = Annotated[
    datetime,
    PlainSerializer(lambda value: value.strftime("%Y-%m-%dT%H:%M:%S"), return_type=str, when_used="json"),
]
