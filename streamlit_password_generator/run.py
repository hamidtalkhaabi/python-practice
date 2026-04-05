import streamlit as st

from src.password_generator import PinGenerator, RandomPasswordGenerator, WordPasswordGenerator

st.title(":zap: Password Generator App :1234:")
st.image("https://img.freepik.com/premium-vector/password-logo-design_861234-5569.jpg", width=250)


options = st.radio("Select Password Type:", ("PIN", "Random Password", "Word-based Password"))
if options == "PIN":
    length = st.number_input("Select PIN Length:", min_value=4, max_value=32, value=4)
    generator = PinGenerator(length=length)
elif options == "Random Password":
    length = st.slider("Select Password Length:", 8, 64)
    include_symbols = st.toggle("Include Symbols", value=True)
    include_numbers = st.toggle("Include Numbers", value=True)
    generator = RandomPasswordGenerator(
        length=length, include_symbols=include_symbols, include_numbers=include_numbers
    )
else:
    num_words = st.slider("Number of Words:", 2, 10, 6)
    separator = st.text_input("Separator:", value="-")
    generator = WordPasswordGenerator(num_words=num_words, separator=separator)

st.write(f"Generated Password: {generator.generate()}")
