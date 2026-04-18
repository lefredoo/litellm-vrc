from litellm.proxy import proxy_server
import os

# Force le chargement de la config au démarrage
os.environ["LITELLM_CONFIG"] = "litellm_config.yaml"

app = proxy_server.app