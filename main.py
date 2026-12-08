from random import randint
from time import sleep_ms, ticks_ms
from machine import PWM, Pin
import neopixel

perur = 13
hatalari = PWM(Pin(18))
hatalari.duty_u16(0)


def hljod(tidni):
  hatalari.freq(tidni)
  hatalari.duty_u16(15000)
  sleep_ms(30)
  hatalari.duty_u16(0)


def intro():
  np1.fill((200, 0, 0))
  np2.fill((200, 0, 0))
  np1.write()
  np2.write()
  hatalari.freq(440)
  hatalari.duty_u16(25000)
  sleep_ms(300)
  hatalari.duty_u16(0)
  sleep_ms(300)

  np1.fill((200, 150, 0))
  np2.fill((200, 150, 0))
  np1.write()
  np2.write()
  hatalari.freq(440)
  hatalari.duty_u16(25000)
  sleep_ms(300)
  hatalari.duty_u16(0)
  sleep_ms(300)

  np1.fill((0, 200, 0))
  np2.fill((0, 200, 0))
  np1.write()
  np2.write()
  hatalari.freq(880)
  hatalari.duty_u16(25000)
  sleep_ms(300)
  hatalari.duty_u16(0)
  sleep_ms(300)


def sigur(np_sigur):

  np_sigur.fill((0, 200, 0))
  np_sigur.write()
  hatalari.freq(523)
  hatalari.duty_u16(30000)
  sleep_ms(150)
  np_sigur.fill((0, 0, 0))
  np_sigur.write()
  hatalari.duty_u16(0)
  sleep_ms(100)

  np_sigur.fill((0, 200, 0))
  np_sigur.write()
  hatalari.freq(659)
  hatalari.duty_u16(30000)
  sleep_ms(150)
  np_sigur.fill((0, 0, 0))
  np_sigur.write()
  hatalari.duty_u16(0)
  sleep_ms(100)

  np_sigur.fill((0, 200, 0))
  np_sigur.write()
  hatalari.freq(784)
  hatalari.duty_u16(30000)
  sleep_ms(150)
  np_sigur.fill((0, 0, 0))
  np_sigur.write()
  hatalari.duty_u16(0)
  sleep_ms(100)


np1 = neopixel.NeoPixel(Pin(8), perur)
np2 = neopixel.NeoPixel(Pin(37), perur)

led1 = Pin(13, Pin.OUT)
led2 = Pin(11, Pin.OUT)
led3 = Pin(9, Pin.OUT)
led4 = Pin(36, Pin.OUT)
led5 = Pin(38, Pin.OUT)
led6 = Pin(47, Pin.OUT)

takki_p1_vin = Pin(14, Pin.IN, Pin.PULL_UP)
takki_p1_hopp = Pin(12, Pin.IN, Pin.PULL_UP)
takki_p1_haeg = Pin(10, Pin.IN, Pin.PULL_UP)
takki_p2_vin = Pin(35, Pin.IN, Pin.PULL_UP)
takki_p2_hopp = Pin(48, Pin.IN, Pin.PULL_UP)
takki_p2_haeg = Pin(21, Pin.IN, Pin.PULL_UP)

takki1_stada_adur = 1
takki2_stada_adur = 1
takki3_stada_adur = 1
takki4_stada_adur = 1
takki5_stada_adur = 1
takki6_stada_adur = 1

led1.value(1)
led3.value(1)
led4.value(1)
led6.value(1)

sidasti_p2 = 0
sidasti_p1 = 0
hradi_p1 = 1
hradi_p2 = 1

timi_p1 = 0
timi_p2 = 0

p1_count = 0
p2_count = 0

p1_stada = 1
p2_stada = 1

rand1 = ticks_ms()
rand2 = ticks_ms()
random1 = randint(1000, 5000)
random2 = randint(1000, 5000)
hindrun1_timi = 0
hindrun2_timi = 0

intro()

while True:
  takki1_stada = takki_p1_vin.value()
  takki2_stada = takki_p1_hopp.value()
  takki3_stada = takki_p1_haeg.value()
  takki4_stada = takki_p2_vin.value()
  takki5_stada = takki_p2_hopp.value()
  takki6_stada = takki_p2_haeg.value()
  
  if led2.value() == 0 and ticks_ms() - rand1 > random1:
    hljod(440)
    led2.value(1)
    hindrun1_timi = ticks_ms()

  if led2.value() == 1 and ticks_ms() - hindrun1_timi > 1000:
    led2.value(0)
    hradi_p1 = 0.5
    rand1 = ticks_ms()
    random1 = randint(1000, 5000)

  if led5.value() == 0 and ticks_ms() - rand2 > random2:
    hljod(440)
    led5.value(1)
    hindrun2_timi = ticks_ms()

  if led5.value() == 1 and ticks_ms() - hindrun2_timi > 1000:
    led5.value(0)
    hradi_p2 = 0.5
    rand2 = ticks_ms()
    random2 = randint(1000, 5000)

  if takki1_stada_adur == 1 and takki1_stada == 0:
    p1_count += hradi_p1
    hljod(250)
    if sidasti_p1 == 1:
      hradi_p1 = 0.5
    timi_p1 = ticks_ms()
    sidasti_p1 = 1
  takki1_stada_adur = takki1_stada

  if takki2_stada_adur == 1 and takki2_stada == 0 and led2.value() == 1:
    led2.value(0)
    hradi_p1 = 1
    hljod(880)
    rand1 = ticks_ms()
    random1 = randint(1000, 5000)
  takki2_stada_adur = takki2_stada

  if takki3_stada_adur == 1 and takki3_stada == 0:
    p1_count += hradi_p1
    hljod(280)
    if sidasti_p1 == 2:
      hradi_p1 = 0.5
    timi_p1 = ticks_ms()
    sidasti_p1 = 2
  takki3_stada_adur = takki3_stada

  if takki4_stada_adur == 1 and takki4_stada == 0:
    p2_count += hradi_p2
    hljod(250)
    if sidasti_p2 == 1:
      hradi_p2 = 0.5
    timi_p2 = ticks_ms()
    sidasti_p2 = 1
  takki4_stada_adur = takki4_stada

  if takki5_stada_adur == 1 and takki5_stada == 0 and led5.value() == 1:
    led5.value(0)
    hradi_p2 = 1
    hljod(880)
    rand2 = ticks_ms()
    random2 = randint(1000, 5000)
  takki5_stada_adur = takki5_stada

  if takki6_stada_adur == 1 and takki6_stada == 0:
    p2_count += hradi_p2
    hljod(280)
    if sidasti_p2 == 2:
      hradi_p2 = 0.5
    timi_p2 = ticks_ms()
    sidasti_p2 = 2
  takki6_stada_adur = takki6_stada

  if ticks_ms() - timi_p1 > 3000:
    hradi_p1 = 1
    sidasti_p1 = 0

  if ticks_ms() - timi_p2 > 3000:
    hradi_p2 = 1
    sidasti_p2 = 0

  if p1_count >= 10:
    p1_count = 0
    p1_stada += 1
    hljod(600)
    if p1_stada >= perur -1:
      sigur(np1)
      p1_stada = 1
      p2_stada = 1
      p1_count = 0
      p2_count = 0
      intro()

  if p2_count >= 10:
    p2_count = 0
    p2_stada += 1
    hljod(600)
    if p2_stada >= perur -1:
      sigur(np2)
      p1_stada = 1
      p2_stada = 1
      p1_count = 0
      p2_count = 0
      intro()

  np1.fill((0, 0, 0))
  np2.fill((0, 0, 0))

  np1[p1_stada] = (0, 150, 0)
  np2[p2_stada] = (0, 0, 150)

  np1.write()
  np2.write()

