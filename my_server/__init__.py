from flask import Flask
from my_server.config import Config
from flask_mailman import Mail

app = Flask(__name__)
app.config.from_object(Config)
mail = Mail(app)
mail.init_app(app)

from my_server import adminroutes
from my_server import userroutes