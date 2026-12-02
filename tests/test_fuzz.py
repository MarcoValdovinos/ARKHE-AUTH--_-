import atheris
import sys
from core.verifier.verifier import verify_receipt
def TestOneInput(data):
    try:
        verify_receipt(data)
    except Exception:
        pass
atheris.Setup(sys.argv, TestOneInput)
atheris.Fuzz()
