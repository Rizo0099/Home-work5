class Founder:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def use_power(self):
        return "Управляет чистой энергией рода"


class FireBranch(Founder):
    def use_power(self):
        return "Управляет первородным пламенем"


class WaterBranch(Founder):
    def use_power(self):
        return "Управляет течением воды"


class FlameMaster(FireBranch):
    def cast_fireball(self):
        return "Запускает огромный огненный шар!"


class VolcanoLord(FireBranch):
    def create_volcano(self):
        return "Вызывает извержение вулкана!"


class IceMaster(WaterBranch):
    def freeze_enemy(self):
        return "Замораживает противника насмерть!"


class StormCaller(WaterBranch):
    def summon_storm(self):
        return "Призывает разрушительный шторм!"


class FireEmperor(FlameMaster):
    def use_power(self):
        return "Магия вышла на ультимативный уровень: Всепоглощающее пламя императора!"


class FrostKing(IceMaster):
    def use_power(self):
        return "Магия вышла на ультимативный уровень: Абсолютный ноль короля льда!"


class ElementalKing(FlameMaster, IceMaster):
    def __init__(self, name, age):
        super().__init__(name, age)

    def use_power(self):
        return "Гармонично сочетает в себе лёд и пламя, возводя магию стихий на абсолютный уровень"


emperor = FireEmperor("Алистер", 150)
hybrid = ElementalKing("Зефир", 200)

print(emperor.name, emperor.age)
print(emperor.use_power())
print(emperor.cast_fireball())

print(hybrid.name, hybrid.age)
print(hybrid.use_power())
print(hybrid.freeze_enemy())
print(hybrid.cast_fireball())