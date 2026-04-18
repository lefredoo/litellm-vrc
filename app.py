import os
from litellm.proxy import proxy_server

# Force le chargement explicite de la config
os.environ["LITELLM_CONFIG"] = "litellm_config.yaml"

app = proxy_server.app