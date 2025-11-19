import pandas as pd

def list_to_dataframe(data):
    if data != None:
        df = pd.DataFrame(data)
        return {"df": df}
    
    return None