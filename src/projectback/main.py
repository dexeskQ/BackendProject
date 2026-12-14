import uvicorn
from config import ServerConf

from projectback.setup import app

HOST = ServerConf.host
PORT = ServerConf.port
RELOAD = False

if __name__ == "__main__":
    uvicorn.run(app, host=HOST, port=PORT, reload=RELOAD)

    