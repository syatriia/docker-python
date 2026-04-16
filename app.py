# app.py

import openai
import numpy as np
import pandas as pd

def main():
    print("Package versions:")
    print(f"openai: {openai.__version__}")
    print(f"numpy: {np.__version__}")
    print(f"pandas: {pd.__version__}")

if __name__ == "__main__":
    main()