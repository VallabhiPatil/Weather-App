import requests
import streamlit as st
from dotenv import load_dotenv
import os   #laready inbuilt in the python

load_dotenv()

API_KEY=os.getenv("WEATHER_API_KEY")       #to hide the API key we do not write here it is written in .env file

st.set_page_config(page_title="Weather App",page_icon="⛅")
st.title("Weather App ☀️")
st.write("Enter the city name and click on the button to get the weather data")
city=st.text_input("Enter City Name: ")

API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
#formatted string to take the city name

if st.button("Fetch Weather Data: "):
    response=requests.get(API_URL)        
    

    if(response.status_code==200):    #status code also comes in response
        st.success("Data Fetched Successfully")
        data=response.json()      #data is dict here

        #FETCH THE WEATHER DATA IN VARIABLES
        temperature=data["main"]["temp"]
        humidity=data["main"]["humidity"]
        wind_speed=data["wind"]["speed"]
        weather=data["weather"][0]["main"]          #weather is a list of dictionaries

    
        col1,col2=st.columns(2)    #two row two cols
        col3,col4=st.columns(2)
        
        col1.metric(" Temperature",f"🌡️{temperature}℃ ")   #metric(Label,value)
        col2.metric("Humidity",f"💧{humidity}%")
        col3.metric("Wind_speed",f"💨{wind_speed}m/s")
        col4.metric("Weather",f"☁️{weather}")

    else:
        st.error("Invalid City Name")


