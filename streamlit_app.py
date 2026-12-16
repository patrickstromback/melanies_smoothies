
# Import python packages
import streamlit as st
# from snowflake.snowpark.context import get_active_session 
import os
import sys
#import requests
from snowflake.snowpark.functions import col

st.write(sys.version)
try:
  import requests
  st.success(f"Requests installed: {requests.__version__}")
except ImportError as e:
  st.error(str(e))

# Write directly to the app
st.title(f":cup_with_straw: Customize Your Smoothie :cup_with_straw: ")
st.write(
  """Choose the fruits you want in your custom smoothie!
  """
)

name_on_order = st.text_input("Name on Smoothie")
st.write("The name on your smoothie will be: ", name_on_order)

cnx = st.connection("snowflake")
session = cnx.session()

##option = st.selectbox(
##    'What is your favourite fruit?',
##    ('Banana', 'Strawberries', 'Peaches'))
##
##st.write('Your favourite fruit is: ' , option)

#session = get_active_session()
my_dataframe = session.table("smoothies.public.fruit_options").select(col('FRUIT_NAME'))
#st.dataframe(data=my_dataframe, use_container_width=True)

ingredients_list = st.multiselect(
    'choose up to 5 ingredients:'
    ,my_dataframe
    ,max_selections =5 )

if ingredients_list:
    #st.write(ingredients_list)
    #st.text(ingredients_list)

    Ingredients_string = ''

    for fruit_choosen in ingredients_list:
        Ingredients_string += fruit_choosen + ' '
        smoothiefroot_response = requests.get("https://www.smoothiefroot.com/api/fruit/" + fruit_choosen)
        sf_df = st.dataframe(data = smoothiefroot_response.json(), use_container_width=True)

    my_insert_stmt = """ insert into smoothies.public.orders(ingredients, Name_on_order)
     values ('""" + Ingredients_string + """','""" + name_on_order + """')"""
    time_to_insert = st.button('Submit order')
    
    if time_to_insert:
        session.sql(my_insert_stmt).collect()
        st.success('Your Smoothie ' + name_on_order + ' is ordered!', icon="✅")
  
#smoothiefroot_response = requests.get("https://www.smoothiefroot.com/api/fruit/orange")
#Felaktig jävla exempelkod
#smoothiefroot_response = requests.get("[https://my.smoothiefroot.com/api/fruit/watermelon](https://my.smoothiefroot.com/api/fruit/watermelon)")  
#st.text(smoothiefroot_response.json())
#sf_df = st.dataframe(data = smoothiefroot_response.json(), use_container_width=True)
