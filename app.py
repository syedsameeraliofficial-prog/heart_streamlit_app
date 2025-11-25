import streamlit as st
import pickle

#to load the model
model = pickle.load(open("heart.pkl","rb"))
score = pickle.load(open("score.pkl","rb"))



## for title - Heading
st.title("Heart Attack Prediction Application")



## User inputs
age = st.number_input("Enter your Age", min_value=0)


## dropdown for Gender
gender_map = {
    "Male": 1,
    "Female": 0
}

gender_label = st.selectbox("Select Gender", list(gender_map.keys()))
gender_value = gender_map[gender_label]


## dropdown for Chest pain
cp_map = {
    "Typical angina" : 0,
    "Atypical Angina" : 1,
    "Non Anginal Pain" : 2,
    "Asymptomatic" : 3
}

cp_label = st.selectbox("Select Chest Pain Type", list(cp_map.keys()))
cp_value = cp_map[cp_label]


#Resting Blood Sugar Level
rbp = st.number_input("Enter Resting Blood Sugar Level", min_value=0)


#Cholestrol Level
chol=st.number_input("Enter Cholestrol Level", min_value=0)

#Fasting Blood Sugar > 120??
fbs_map = {
    "False" : 0,
    "True" : 1
}

fbs_label = st.selectbox("Is Fasting Blood Sugar Level is greater than 120 ?", list(fbs_map.keys()))
fbs_value = fbs_map[fbs_label]


##resting electrocardiographic results
recg_map = {
    " Normal" : 0,
    "having ST-T wave abnormality (T wave inversions and/or ST elevation or depression of > 0.05 mV" : 1,
    "showing probable or definite left ventricular hypertrophy by Estes' criteria" : 2
}

recg_label = st.selectbox("resting electrocardiographic results", list(recg_map.keys()))
recg_value = recg_map[recg_label]


#Maximum Heart rate achieved during stress
thalach=st.slider("Maximum Heart rate achieved during stress" , 50 , 250 )


#exercise induced angina
exang_map={"Yes" : 1 , "No" : 0}
exang_label = st.radio("Do you feel Pain Chest after a Physical Activity?" , list(exang_map.keys()))
exang_value= exang_map[exang_label]


#oldpeak value 
oldpeak=st.slider("Value of oldpeak" , 0.0 , 10.0 )


#the slope of the peak exercise ST segment
slope_map = {
    " Upsloping" : 0,
    "Flat" : 1,
    "Downsloping" : 2
}

slope_label = st.selectbox("What is the shape of the slope of the peak exercise ST segment", list(slope_map.keys()))
slope_value = slope_map[slope_label]


#the number of major blood vessels (coronary arteries) that are visibly blocked
ca=st.slider("the number of major blood vessels (coronary arteries) that are visibly blocked" , 0, 3 )


#Thalassemia Test Result
thal_map = {
    "Normal" : 1,
    "Fixed Defect" : 2,
    "Reversible Defect" : 3
}

thal_label=st.selectbox("What is Thalassemia Test Result?" , list(thal_map.keys()))
thal_value = thal_map[thal_label]





#Prediction Part
if st.button("Predict Heart Disease"):
    input_data=[[age , gender_value , cp_value , rbp , chol , fbs_value , recg_value , thalach , exang_value , oldpeak , slope_value , ca , thal_value , ]]
    predicted_hd = model.predict(input_data)
    if predicted_hd == 0:
        st.success("No Heart Disease")
    elif predicted_hd == 1:
        st.error("Kindly Consult a doctor , Your Heart is at risk")


    
    st.warning(f"Model Prediction value is {score*100:.3f}%")






