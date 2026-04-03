import os
from chalice import Chalice
from chalicelib.routes.api import api

app = Chalice(app_name=os.getenv('APP_NAME', 'demo'))


app.register_blueprint(api)
