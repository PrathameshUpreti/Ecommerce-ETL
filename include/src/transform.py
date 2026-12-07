import json 
import pandas as pd

from .cleaning_function import (
    clean_category,
    clean_email,
    clean_title,
    clean_value,
    process_value,
)




def transform_products(path:str)->pd.DataFrame:

    with open(path) as f:

        df = pd.json_normalize(json.load(f))

    df.columns = [ "_".join(c.strip().split()).replace(".","_").lower() for c in df.columns]

    

    df["loaded_at"] = pd.Timestamp.now(tz="UTC").tz_localize(None)


    df['title'] = df['title'].apply(clean_title)

    df['description'] =df['description'].str.strip()

    df['price'] = df['price'].apply(process_value)

    df['category'] = df['category'].apply(clean_category)

    df['category'] = df['category'].replace({
            "Men'S Clothing" :"Mens Clothing",
            "Women'S Clothing" :"Women Clothing"
        })

    df['rating_rate'] = df['rating_rate'].apply(process_value)

    df['rating_count'] = df['rating_count'].apply(clean_value)

    df=df.drop(columns=['image'],errors='ignore')


    return df


def transform_users(path:str)->pd.DataFrame:

    with open(path) as f:

        df = pd.json_normalize(json.load(f))

    df.columns=["_".join(c.strip().split()).replace(".","_").lower()    for c  in df.columns]

    df["loaded_at"] = pd.Timestamp.now(tz="UTC").tz_localize(None)

    df['full_name'] = (
        df['name_firstname'].fillna("").str.strip() +" "+ df["name_lastname"].fillna("").str.strip()
    ).str.strip().str.title()


    df['email'] =df['email'].apply(clean_email)

    df['street_address'] = (
        df['address_number'].fillna("").astype(str).str.strip()+ " "+df['address_street'].fillna("").str.strip().str.title() 
    ).str.strip()

    df = df.rename(columns={
        "address_geolocation_lat":"latitude",
        "address_geolocation_long":"longitude",
        "address_city":"city",
        "address_zipcode":"zipcode"
    })

    df = df.drop(
        columns=[
            "name_firstname",
            "name_lastname",
            "address_number",
            "address_street",
            "__v",
            "password",
        ],
        errors="ignore",
    )

    return df

def transform_carts(path:str)->pd.DataFrame:

    with open(path) as f:
        
        df = pd.json_normalize(
        json.load(f),
        record_path="products",
        meta=["id", "userId", "date"]
        )

    df= df.rename(columns={
            "id":"cart_id",
            "userId":"user_id",
            "productId":"product_id"

        })
    df.columns = [ "_".join(c.strip().split()).replace(".","_").lower() for c in df.columns]

    
    df['quantity'] = df['quantity'].apply(clean_value)

    df['date'] = pd.to_datetime(df['date']).dt.tz_localize(None)

    df = df[["cart_id", "user_id", "date", "product_id", "quantity"]]

    df["loaded_at"] = pd.Timestamp.now(tz="UTC").tz_localize(None)

    return df









        






