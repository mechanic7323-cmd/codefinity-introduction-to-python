bobs_age = 17
alices_age = 20
johns_age = 10
mikes_age = 18

# 1. Fix Bob & John: use comparison operators, not a hard-coded False
can_bob_and_john_enter = (bobs_age >= 18) and (johns_age >= 18)

# 2. Fix Alice or Mike: correct the spelling of True and use comparisons
can_alice_or_mike_enter = (alices_age >= 18) or (mikes_age >= 18)

# 3. Fix Bob, Alice & John together: use comparisons and True spelling
can_bob_alice_john_enter = (bobs_age >= 18) and (alices_age >= 18) and (johns_age >= 18)

# Testing
print("Can Bob and John enter the park together? ", can_bob_and_john_enter)
print("Can Alice or Mike enter the park? ", can_alice_or_mike_enter)
print("Can Bob, Alice and John all enter the park together? ", can_bob_alice_john_enter)