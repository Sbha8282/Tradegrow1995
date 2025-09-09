
# Load environment variables from .env or production.env
from dotenv import load_dotenv
import os
if os.path.exists('production.env'):
    load_dotenv('production.env')
else:
    load_dotenv()

from app import app

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
