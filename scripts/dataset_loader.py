import pandas as pd

def load_dataset(path):
    dataset = pd.read_csv(path)
    
    print("Dataset Loaded Successfully")
    print(dataset.head())

    return dataset

if __name__ == "__main__":
    load_dataset("sample_dataset.csv")