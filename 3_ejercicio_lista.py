import streamlit as st
st.title("🛒 Producto destacado")

#ve a la API:  https://fakestoreapi.com/products
# CORRE ESTE PROGRAMA CON: streamlit run 4_ejercicio_lista.py

productos = [
        "Backpack for Laptops",
        "https://fakestoreapi.com/img/81fPKd-2AYL._AC_SL1500_t.png",
        89.99,
        "Fits 15 Laptops"
    ]
    

st.image(productos[1], width=250)
st.subheader(productos[0])
st.write("💲 Precio:", productos[2])
st.write("📝", productos[3])
st.divider()

#* Ciclo for para recorrer la lista de productos, por cada producto dentro de la lista.
# for producto in productos:            #TODO: USALO CUANDO HAGAS LA MATRIZ PARA RECORRER ELE POR ELE
#     st.image(producto[1], width=250)  #TODO: INDENTA Y QUITA LA "S" al final
#     st.subheader(producto[0])
#     st.write("💲 Precio:", producto[2])
#     st.write("📝", producto[3])
#     st.divider()

# TODO: tipo de dato Dict (los objetos)
#? ir a: 4_iterables_dict.py