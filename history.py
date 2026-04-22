log = open('/home/pi/.ros/log/4435003c-34dc-11f1-9bd8-88a29e6c9104/voice_nav_node-3.log', encoding='utf-8')
rooms=[]
num = 0
True_rooms ={
    'лабораторию':'лаборатория',
    'мастерскую':'мастерская',
    'кабинет':'кабинет',
}
for line in log:
    if 'Перемещение к точке:' in line:
        rooms.append(line.split(точке:)[1].strip())

rooms = [True_rooms.get(x,x) for x in rooms]

for i in rooms:
    room = rooms[i]
    
    table_lines.append(f'{num}' '.' '\n'{room})
    num +=1

with open ('/home/pi/history.txt','w',encoding = 'utf-8') as f:
    for line in table_lines:
        f.write(line + '\t')

for line in table_lines:
    print(line)