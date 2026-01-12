import os,sys

sys.path.append(os.getcwd())

from app.authentication.login import Dashboard

dashboard = Dashboard()
dashboard.run()
