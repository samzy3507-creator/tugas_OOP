class Hero:
    def __init__(self, nama, role, tipe, hp, damage, heal=0):
        self.nama = nama
        self.role = role
        self.tipe = tipe      
        self.hp = hp
        self.max_hp = hp
        self.damage = damage if damage > 0 else 1
        self.heal = heal

    def attack(self, musuh):
        if self.hp <= 0:
            print(self.nama, "tidak bisa nyerang dah mati")
            return

        if musuh.hp <= 0:
            print(musuh.nama, "sudah mati")
            return

        musuh.hp -= self.damage
        if musuh.hp < 0:
            musuh.hp = 0

        print(self.nama, "menyerang", musuh.nama, "damage", self.damage)
        print("HP", musuh.nama, "=", musuh.hp)

    def heal_target(self, teman):
        if self.hp <= 0:
            print(self.nama, "nggak bisa heal")
            return

        if teman.hp <= 0:
            print(teman.nama, "dah mati")
            return

        teman.hp += self.heal
        if teman.hp > teman.max_hp:
            teman.hp = teman.max_hp

        print(self.nama, "heal", teman.nama, "sebanyak", self.heal)
        print("HP", teman.nama, "=", teman.hp)

    def rage_mode(self):
        if self.tipe == "boss":
            if self.hp <= self.max_hp / 2:
                print("😈 Lord memasuki RAGE MODE!")
                self.damage *= 2

lancelot = Hero("Lancelot", "Assasin", "hero", 200, 20)
lunox = Hero("Lunox", "Mage", "hero", 120, 40)
luoi = Hero("Luoi", "Support", "hero", 130, 10, 30)

buff = Hero("Buff", "Monster", "normal", 80, 15)
lord = Hero("Lord", "Boss", "boss", 300, 30)

print("===⚔️ Party KFC squad melawan Buff ===")

lancelot.attack(buff)
lunox.attack(buff)

print("===🔥 Party KFC squad melawan Lord ===")

lunox.attack(lord)
lancelot.attack(lord)

lord.rage_mode()

lord.attack(lancelot)
luoi.heal_target(lancelot)
