from dotenv import load_dotenv
from dataclasses import dataclass
import os


_ = load_dotenv()


@dataclass(frozen=True)
class ServerConf:
    port: int = int(os.getenv("BACKEND_PORT", "8000"))
    host: str = os.getenv("BACKEND_HOST", "localhost")


