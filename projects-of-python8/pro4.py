codes = [    " pr1020 ",    "PR2040",    "PR1020",    "XX3000",    "PRABC1",    "pr3000",    "PR12345"]
valid_codes = []
invalid_codes = []
for i in range(len(codes)):
    codes[i] = codes[i].strip().upper()
for code in codes:
    if code.startswith('PR') and len(code) == 6 and code[2:].isdigit():
        valid_codes.append(code)
    else:
        invalid_codes.append(code)
for code in valid_codes:
    print(code , ': count of valid codes:' , valid_codes.count(code))
uniqe_codes = []
for code in valid_codes:
    if code not in uniqe_codes:
        uniqe_codes.append(code)
print('valid codes:' , valid_codes)
print('invalid codes:' , invalid_codes)
print('uniqe codes:' , uniqe_codes)