"""No retrieval: just ask the model."""
import sys
from model import ask
print(ask([{"role": "system", "content": "You are Larkfield's IT help assistant. Answer using the articles you know."},
           {"role": "user", "content": sys.argv[1]}]).choices[0].message.content)
