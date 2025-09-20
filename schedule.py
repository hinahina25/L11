import streamlit as st
import streamlit_calendar as st_calendar
if 'count' not in st.session_state:
    st.session_state.count=0
if 'event_list' not in st.session_state:
    st.session_state.event_list=[0]
def addevent(sd,st_,ed,et,ti):
    event={
        'id': f'{st.session_state.count}', # イベントを識別するためのID。重複不可
        'title': f'{ti}', # イベント名
        'start': f'{sd}T{st_}', # 時間帯も指定する
        'end': f'{ed}T{et}', # 時間帯も指定する
    }
    if st.session_state.count==0:
        st.session_state.event_list[st.session_state.count]=event
    else:
        st.session_state.event_list.append(event)
title=st.text_input("イベントの名前")
start_date=st.date_input("イベントの最初の日付")
start__time=st.time_input("イベントの最初の時間")
end_date=st.date_input("イベントの最後の日付")
end_time=st.time_input("イベントの最後の時間")

# calendarにはイベント一覧を配列にして渡す

# options = {
#     'initialView': 'timeGridWeek',
# }
if st.button("予定を増やす"):
    addevent(start_date,start__time,end_date,end_time,title)
    st.session_state.count += 1
# イベントを表示するカレンダーを作成
cal = st_calendar.calendar(events= st.session_state.event_list)
st.write(cal)
