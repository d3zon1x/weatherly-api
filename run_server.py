
import uvicorn
from config import settings

if __name__ == "__main__":
    print(f"Starting {settings.APP_NAME} v{settings.APP_VERSION}")
    print(f"Server will be available at: http://localhost:8000")
    print(f"API Documentation: http://localhost:8000/docs")
    print(f"Debug mode: {'ON' if settings.DEBUG else 'OFF'}")

    if not settings.OPENWEATHER_API_KEY or settings.OPENWEATHER_API_KEY == "your_api_key_here":
        print("set your OpenWeatherMap API key in .env file")

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )
