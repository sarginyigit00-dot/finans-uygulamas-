"""
WSGI Entry Point for Vercel
"""
from app import app

# Vercel serverless handler
def handler(request, context):
    return app(request, context)

if __name__ == "__main__":
    app.run()
