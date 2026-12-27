import streamlit as st
import plotly.express as px
import requests as rq
from backend import get_data
import os

API_KEY = os.getenv('API_KEY')
url = 'https://api.openweathermap.org/data/2.5/forecast'

st.title('Weather Forecast for the Next Days')

place = st.text_input('Place: ', value='Tokyo')
st.write(place)

days = st.slider('Forecast Days', 
                 min_value=1,
                 max_value=5,
                 help='Select the number of forecasted day')

option = st.selectbox('Select data to view', ('Temperature', 'Sky'))


if place:
    try:
        x_data, y_data = get_data(place, days, option, API_KEY, url)
        
        if days == 1:
            st.subheader(f"{option} for the next day in {place}")
        else:
            st.subheader(f"{option} for the next {days} days in {place}")
    
    
        if option == 'Temperature':
            figure = px.line(x=x_data,
                            y=y_data,
                            labels={'x': 'Date',
                                    'y': 'Temperature (C)'})
            st.plotly_chart(figure)
            
        elif option == 'Sky':
            cols = st.columns(3)
            
            for index, (x, y) in enumerate(zip(x_data, y_data)):
                with cols[index % 3]:
                    st.image(y, width=100)
                    
                    date_written = ''
                    if 11 <= x.day <= 13:
                        date_written = 'th'
                    elif x.day % 10 == 1:
                        date_written = 'st'
                    elif x.day % 10 == 2:
                        date_written = 'nd'
                    elif x.day % 10 == 3:
                        date_written = 'rd'
                    else:
                        date_written = 'th'
                    
                    if x.strftime('%I').startswith('0'):
                        cleaned_time = x.strftime('%I').strip('0')
                    else:
                        cleaned_time = x.strftime('%I')
                        
                    st.write(f"{x.strftime('%A')} {x.day}{date_written} {cleaned_time}{x.strftime('%p')}")
                    st.write('')
                    st.write('')      
                    
    except rq.exceptions.HTTPError as error:
        error_message = error.response.json().get('message', str(error))
        st.error(f"Error: {error_message}")
        
    except rq.exceptions.ConnectionError:
        st.error('Unable to connect to the weather service.')
        
    except rq.exceptions.Timeout:
        st.error('The request timed out. Please try again.')
        
    except rq.exceptions.RequestException as error:
        st.error(f"An unexpected request error occured: {error}")