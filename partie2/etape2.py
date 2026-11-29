#lancer : py etape2.py

from etape1 import experience
from regles import majorite_simple, gagne_reste_perd_change, imitation

experience("MAJORITE (référence étape 1)", majorite_simple, -1)
experience("GAGNE-RESTE PERD-CHANGE", gagne_reste_perd_change, -1)
experience("IMITATION", imitation, -1)

