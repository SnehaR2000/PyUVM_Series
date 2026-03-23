class TemperatureConverter:
    temp = 0.0

    def __init__(self, temp):
      self.temp = temp

    def set_temperature(self, temp):
      self.temp = temp

    def get_temperature_in_fahrenheit(self):
      return self.temp * 1.8 + 32



t1 = TemperatureConverter(0.0)
print('temp:',t1.temp)

t1.set_temperature(25.5)
result = t1.get_temperature_in_fahrenheit()
print('temperature in Fahrenheit :', result)




