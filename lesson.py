import math

num = 1
name = 'Mike'
is_ok = True

print(num, type(num))
print(name, type(name))
print(is_ok, type(is_ok))

name = '1'
new_num = int(num)
print(new_num, type(new_num))

#sepで区切れる
print('Hi', 'Mike', sep=',')

#end='\n'の'\n'を消すと改行しなくなる。デフォルトは改行
print('Hi', 'Lisa', sep=',', end='\n')
print('Hi', 'Kazuki', sep=',',end='\n')

pie = 3.1415151515
print(pie)
print(round(pie, 2)) #3.14

#平方根
result = math.sqrt(25)
print(result)

print('hello')
print("hello")

print("I don't know") #print('I don't know')シングルクォートで書けない
print('I don\'t know')  #\を前に書くとOK

print('say "I don\'t know"') #OK
print("say \"I don\'t know\"")  #OK

print(r'C:\name\name') #本来ならば改行されてしまうが、rを前に付けることでOK

#ダブルクォート3つで自動で改行
print("""
line1
line2
line3
"""
)

#このままでは空白行ができてしまう
print("#############")
print("""
line1
line2
line3
"""
)
print("#############")

print()

#なので、\で改行をエスケープする
print("#############")
print("""\
line1
line2
line3\
"""
)
print("#############")

#3回連続でHi、+で文字列連結
print('Hi.' * 3 + 'Mike')

print('##############')

word = 'python'
print(word[0])#0番目
print(word[1])#1番目
print(word[-1])#最後の文字
print(word[0:2])#py(0から2番目まで([2]は含まない))
print(word[:2])#py(最初から2番目まで([2]は含まない))
print('######################')
print(word[2:])#2番目から最後の文字まで
print('######################')

word = 'j' + word[1:]#最初の文字pをjに置き換える。
print(word)#jython

print(len(word))#文字列の長さ

#########################

s = 'My name is Mike. Hi Mike.'
print(s)
is_start = s.startswith('My')
print(is_start)
is_start = s.startswith('X')
print(is_start)

print('######################')

print(s.find('Mike')) #11番目にMikeがあると返ってくる
print(s.rfind('Mike')) #後ろから検索して、前から何番目からかを返す
print(s.count('Mike'))#Mikeという文字列が何個あるか
print(s.capitalize())#最初の文字以外を小文字にする
print(s.title())#全てをワードの最初の文字を大文字にする
print(s.upper())
print(s.lower())
print(s.replace('Mike', 'Nancy'))

print('######################')

print('a is {} {} {}'.format(1,2,3))#数字は型変換されてstrになっている
print('a is {0} {1} {2}'.format(1,2,3))
print('a is {2} {1} {0}'.format(1,2,3))

print('My name is {name} {family}. Watashi ha {family} {name}'.format(name = 'Risa', family='Honda'))

print('####################')
name = 'Kazuki'
family = 'Honda'
print(f'My name is {name} {family}. Watashi ha {family} {name}')

print('####################')
#リスト
n = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(n[::2])#1つ飛ばしで出力
print(n[::-1])#逆から出力

s = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
s[0] = 'X'
print(s)

print(s[2:5])#スライスでcdeを表示
s[2:5] = ['C', 'D', 'E']#大文字に変換
print(s)

#リストを空にする
s[:] = []
print(s)

#リストへの追加
n = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(n)
n.append(100)
print(n)

#リストの一番初めに追加
n.insert(0, 200)
print(n)

#一番最後の100を取り出したい
n.pop()
print(n)

#一番先頭を取り出したい
n.pop(0)
print(n)

#delで消す※強力なので使うときは要注意
del n[0]
print(n)#1が消える

del n#リストn自体が消えてしまう

n = [1,2,2,2,3]
n.remove(2)#2を消す
print(n)
n.remove(2)
n.remove(2)
print(n)#全ての2が消された

#リストの結合
a = [1,2,3,4,5]
b = [6,7,8,9,10]
x = a + b
print(x)

######
print(a)
print(b)
a += b
print(a)

######
x = [1,2,3,4,5]
y = [6,7,8,9,10]
x.extend(y)
print(x)

#######
r = [1,2,3,4,5,1,2,3]
print(r.index(3))
print(r.index(3,3))

#3の個数
print(r.count(3))

#rの中に5があるか
if 5 in r:
    print('exist')

#1,1,2,2,3,3,4,5
r.sort()
print(r)

#5,4,3,3,2,2,1,1
r.sort(reverse=True)
print(r)

#1,1,2,2,3,3,4,5
r.reverse()
print(r)

s = 'My name is Mike.'
to_split = s.split(' ')
print(to_split)

x = ' '.join(to_split)
print(x)

#リストのコピー
x = [1,2,3,4,5]
y = x.copy()#大事
print('y = ', y)
print('x = ', x)
