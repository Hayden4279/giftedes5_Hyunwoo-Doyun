import matplotlib.pyplot as plt
import matplotlib.animation as animation
import serial
ser = serial.Serial('COM14', 9600, timeout=1) #시리얼 통신을 수신하기위한 준비
plt.rc('font', family='Malgun Gothic') #폰트 설정
plt.rc('axes', unicode_minus=False) #음수 정상 출력 
fig, ax = plt.subplots()
temps = []  # 온도 데이터 저장

def update(frame):
    line = ser.readline().decode('utf-8').strip() #시리얼 통신 수신
    temps.append(float(line)) #온도를 리스트에 추가
    ax.clear()
    ax.plot(temps)
    ax.set_title("실시간 온도") #제목 지정
    ax.set_ylabel("°C") #y라벨 지정
    ax.set_xlabel("시간") #x라벨 지정

ani = animation.FuncAnimation(fig, update, interval=1000)  # 1초마다 갱신
plt.show() #그래프 보이기