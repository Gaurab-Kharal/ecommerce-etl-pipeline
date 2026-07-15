from src.db import engine
with engine.connect() as conn:
    print("connected sucessfully")