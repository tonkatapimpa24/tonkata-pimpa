import streamlit as st

# Начални данни
games = ["Minecraft", "FIFA", "Minecraft Dungeons", "The Sims 4", "GTA V"]
genres = ["Приключенска", "Спортна", "Екшън", "Симулация", "Екшън"]

# Задача 1: Заглавие на приложението
st.title("🎮 Моята колекция от игри")

# Задача 5: Извеждане на общия брой игри
st.write("Общ брой игри в колекцията:", len(games))
st.divider()

# Задача 2: Извеждане на всички игри чрез цикъл for
st.header("Списък с игри")
for i in range(len(games)):
    st.subheader(games[i])
    st.write("Жанр:", genres[i])
    st.divider()

# Задача 3: Търсене на игра по име
st.header("Търсене на игра")
search_game = st.text_input("Въведете име на игра:")

if st.button("Провери"):
    if search_game in games:
        st.success("Играта е в колекцията!")
    else:
        st.error("Тази игра не е намерена!")

st.divider()

# Задача 4: Избор на жанр чрез падащо меню и проверка с if-elif-else
st.header("Любим жанр")
selected_genre = st.selectbox(
    "Изберете жанр:",
    ["Приключенска", "Спортна", "Екшън", "Симулация"]
)

if selected_genre == "Приключенска":
    st.info("Обичате приключения!")
elif selected_genre == "Спортна":
    st.info("Обичате спортни игри!")
elif selected_genre == "Екшън":
    st.info("Обичате динамични игри!")
elif selected_genre == "Симулация":
    st.info("Обичате игри, в които създавате свой свят!")
