import streamlit as st

# Настройка на страницата да е на цяла ширина (за да се поберат колоните добре)
st.set_page_config(layout="wide")

# Начални данни
games = ["Minecraft", "FIFA", "Minecraft Dungeons", "The Sims 4", "GTA V"]
genres = ["Приключенска", "Спортна", "Екшън", "Симулация", "Екшън"]

# Масив със снимки (може да използвате и локалните си файлове от папка images/)
images = [
    "https://unsplash.com",
    "https://unsplash.com",
    "https://unsplash.com",
    "https://unsplash.com",
    "https://unsplash.com"
]

# Задача 1: Заглавие на приложението
st.title("🎮 Моята колекция от игри")

# Задача 5: Извеждане на общия брой игри
st.write("Общ брой игри в колекцията:", len(games))
st.divider()

# Задача 2: Извеждане на игрите в редица от картички чрез цикъл for
st.header("Списък с игри")
cols = st.columns(5)  # Създаваме 5 колони една до друга

for i in range(len(games)):
    with cols[i]:
        with st.container(border=True):  # Създава рамката на картичката
            st.subheader(games[i])
            st.image(images[i], use_container_width=True)
            st.write("Жанр:", genres[i])

st.divider()

# Разделяме търсенето и жанра в 2 колони за по-подреден вид
col_search, col_genre = st.columns(2)

with col_search:
    # Задача 3: Търсене на игра по име
    st.header("Търсене на игра")
    search_game = st.text_input("Въведете име на игра:")

    if st.button("Провери"):
        if search_game in games:
            st.success("Играта е в колекцията!")
        else:
            st.error("Тази игра не е намерена!")

with col_genre:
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
