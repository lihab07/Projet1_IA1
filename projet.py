import streamlit as st 
from matplotlib import pyplot as plt 
import seaborn as sns 
from pandas import read_csv
import pandas as pd 
from pandas.plotting import scatter_matrix

st.sidebar.title("Projet")
menu=st.sidebar.selectbox("Navigation : ",["Acceuil","Données","Visualisation",'Rapport'])

try:
    data=read_csv('housing.csv')
    index=[f'Logement_{x}' for x in range(1,20641)]
    data.index=index
except Exception as e:
    st.write(e)

st.markdown(
        """
        <div style='text-align:center;'>
        <h1 style ='color:red'> Projet : Housing <h1/>
        </div>
        """,unsafe_allow_html=True
    )

if menu=="Acceuil":
    st.header("Affichage des données :")
    st.dataframe(data)

elif menu=="Données":
    st.subheader("Dimensions des données :")
    st.write(f'Dimension : {data.shape}')
    st.write(f'Nombre de lignes : {data.shape[0]}')
    st.write(f'Nombre de colonnes : {data.shape[1]}')
    
    st.subheader("Affichage des 5 premiers logements :")
    st.dataframe(data.head())
    
    st.subheader("Affichage des 5 dérniers logements :")
    st.dataframe(data.tail())
    
    st.subheader("Types de données :")
    st.write(data.dtypes)
    
    st.subheader("La variance :")
    st.write(data.var(numeric_only=True))
    st.write(data.describe())

    st.subheader('Distribution des logements :')
    figure,ax=plt.subplots()
    data['ocean_proximity'].value_counts().plot(kind='bar',ax=ax)
    ax.set_xlabel('ocean_proximity')
    ax.set_ylabel('Nombre de logements')
    st.pyplot(figure)

elif menu=="Visualisation":
    st.header("Technique de visualisation :")
    st.subheader("Les corrélations :")
    figure,ax=plt.subplots(figsize=(12,12))
    sns.heatmap(data.corr(method='pearson',numeric_only=True),annot=True,fmt='.2f',ax=ax,cmap='coolwarm')
    st.pyplot(figure)

    st.header("Les histogrammes :")
    data.hist(bins=15,grid=True,figsize=(12,12),layout=(3,3))
    st.pyplot(plt.gcf())

    st.header("Histogramme Prix des logements :")
    figure,ax=plt.subplots(figsize=(5,5))
    ax.hist(data['median_house_value'],bins=30)
    ax.set_xlabel('Prix médian des logements')
    ax.set_ylabel('Nombre de logements')
    st.pyplot(figure)

    st.header("Graphe de densité :")
    data.plot(kind='density',layout=(3,3),subplots=True,
        sharex=False,sharey=False,figsize=(20,15))
    st.pyplot(plt.gcf())

    st.header("Boite à Moustaches :")
    data.plot(kind='box',layout=(3,3),subplots=True,
        sharex=False,sharey=False,figsize=(20,15))
    st.pyplot(plt.gcf())

    st.header("Scatter Matrix :")
    scatter_matrix(data,figsize=(25,25),c='g')
    st.pyplot(plt.gcf())

    st.header("Pairplot :")
    sns.pairplot(data,hue='ocean_proximity')
    st.pyplot(plt.gcf())

else:
    st.header("Rapport :")
    st.subheader("Facteurs ayant le plus grand impact sur le prix :")
    corr = data.corr(numeric_only=True)['median_house_value'].sort_values(ascending=False)
    st.write(corr)
    st.write("""En observant les corrélations, on remarque que le revenu médian se distingue clairement des autres 
    variables. C'est celle qui a le lien le plus fort avec le prix des logements. Les autres caractéristiques, 
    comme le nombre de pièces ou l'âge du bâtiment, influencent beaucoup moins la valeur médiane des maisons. 
    Le revenu des habitants du quartier semble donc être l'élément clé dans la valeur d'un logement.""")

    st.subheader("Recommandations pour les agences immobilières :")
    st.write("""Les agences immobilières devraient d'abord évaluer un logement en fonction du revenu du quartier, 
    car c'est le facteur le plus lié au prix. D'autres caractéristiques du logement peuvent être prises en compte, 
    mais elles ont beaucoup moins d'importance.""")