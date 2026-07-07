import pandas as pd

# Reformat data with one-hot encoding and converting booleans to integers. Applied before visualizing the data in 1_explore.ipynb.
def reformat(df: pd.DataFrame) -> pd.DataFrame:
    booleans = ['CryoSleep', 'VIP', 'Transported']
    for index in booleans:
        if index in df.columns:
            df[index] = df[index].map({True: 1, False: 0})

    df['GroupId'] = df['PassengerId'].str.split('_').str[0].astype('int')
    df['NumberInGroup'] = df['PassengerId'].str.split('_').str[1].astype('int')
    df['CabinDeck'] = df['Cabin'].str.split('/').str[0].map({'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4, 'F': 5, 'G': 6, 'T': 7})
    df['CabinNumber'] = df['Cabin'].str.split('/').str[1].astype('float')
    df['CabinSide'] = df['Cabin'].str.split('/').str[2].map({'P': 0, 'S': 1})

    df = df.drop(['Name', 'Cabin', 'PassengerId'], axis=1)

    for index in ['HomePlanet', 'Destination']:
        df = pd.concat([df, pd.get_dummies(df[index], prefix=index, drop_first=True, dtype=int)], axis=1)
    
    return df

# repeat the steps from 2_clean.ipynb to fill in missing values
def reformat_clean(df: pd.DataFrame) -> pd.DataFrame:
    df = reformat(df)
    df = df.drop(['HomePlanet', 'Destination'], axis=1)
    for col in ['CryoSleep', 'VIP']:
        df[col] = df[col].fillna(0.0)
    for col in ['Age', 'RoomService', 'FoodCourt', 'ShoppingMall', 'Spa', 'VRDeck', 'CabinDeck', 'CabinNumber', 'CabinSide']:
        df[col] = df[col].fillna(df[col].mean())
    return df