import streamlit as st
import pickle
from PIL import Image
from pyexpat import features
import pymysql
# conn=pymysql.connect(host='localhost',user='root',password='1234',db='lung1')
# cursor=conn.cursor()


def main():
    st.title(':green[Lung Cancer Prediction]')
    img=Image.open('lung-cancer-screening-banner.jpg')
    st.image(img,width=1000)
    age=st.number_input('Enter the age:')
    smokes=st.number_input('Enter smokes')
    area_quality=st.number_input('Area quality')
    alcohol=st.number_input('Alcohol')
    feature=[age,smokes,area_quality,alcohol]
    model=pickle.load(open('knn_lung.sav','rb'))
    scaler=pickle.load(open('scaler_lung.sav','rb'))
    # result=None

    #prediction button
    pred=st.button('predict')
    if pred: # true
        result=model.predict(scaler.transform([feature]))
        result=result[0]
        if result==0:
            st.write('not cancer patient')
        else:
            st.write('cancer patient')
        query="""insert into prediction_history(age,smoke,areaq,alcohol,result)values
                    (%s,%s,%s,%s,%s)"""
        values=(age,smokes,area_quality,alcohol,result)
        cursor.execute(query,values)
        conn.commit()
        cursor.close()
        st.success('Data saved successfully')
        conn.close()
main()
