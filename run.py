import sys
import uvicorn

if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=8080,
        log_level="info"
    )
