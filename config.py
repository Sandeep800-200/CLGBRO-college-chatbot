
import os


SECRET_KEY = os.environ.get('FLASK_SECRET_KEY') or 'your_super_secret_and_complex_key_here_please_change_me_in_production_environment'


DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'app.db')

