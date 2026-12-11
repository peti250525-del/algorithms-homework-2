READ = 1
WRITE = 2
EXECUTE = 4

user_permissions = 0

print("Initial:", user_permissions, bin(user_permissions))

# 1. Надання прав READ та WRITE через |
user_permissions = user_permissions | READ | WRITE
print("After granting READ & WRITE:", user_permissions, bin(user_permissions))

# 2. Перевірка наявності права EXECUTE через &
can_execute = (user_permissions & EXECUTE) != 0
print("can_execute:", can_execute)

# 3. Вилучення права WRITE через & ~
user_permissions = user_permissions & ~WRITE
print("After removing WRITE:", user_permissions, bin(user_permissions))

# 4. Перемикання (інвертування) права READ через ^
user_permissions = user_permissions ^ READ
print("After toggling READ:", user_permissions, bin(user_permissions))