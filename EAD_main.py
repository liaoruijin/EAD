from sys import argv
from os import system
from Kaisa import Kaisa
from Base64 import base64_decode
from Base64 import base64_encryption

def encryption(user_input):
    return Kaisa(base64_encryption(Kaisa(user_input)))
def decode(user_input):
    return Kaisa(base64_decode(Kaisa(user_input)))

title='''\
======================================================
=   EAD（Encryption and Decode）文件加密与解密系统   =
======================================================
'''

program_about='''\
|======================关于======================|
|       关于EAD(Encryption and Decode)程序       |
|================================================|
|    程序版本：1.00.00-test                      |
|    程序信息：                                  |
|        是否开源：暂未                          |
|        是否允许自由分发副本：是                |
|        帮助开发本程序的人员：                  |
|            1.SYSTEM20750215                    |
|================================================|
|                (本程序持续更新)                |
|================================================|
'''
program_help='''\
|====================帮助文档====================|
|            您好，欢迎查阅帮助文档。            |
|         若有疑问，您可随时查阅此文档。         |
|================================================|
|    1.由于技术限制，本程序仅可用于加密英文、英文|
|符号、数字等，因此您不能将此程序用于中文字符的加|
|密。                                            |
|    2.此程序不会记录任何您的数据，也不会尝试连接|
|互联网（除了在您下载源程序时）。                |
|    3.本程序允许使用命令行方式执行，语法如下：  |
|        EAD.exe E "要加密的字符串"              |
|        EAD.exe D "要解密的字符串"              |
|    4.若您发现了BUG/不足之处，请向以下邮箱发送邮|
|件：Win45324532415332@outlook.com。要是您能协助 |
|开发，请使用上面的邮箱进行联系。                |
|================================================|
'''

first_use_output='''\
---------------------------------------------
|         欢迎使用EAD加密与解密系统         |
|-------------------------------------------|
|    此文档用于向您介绍EAD加密与解密系统    |
|的用处与用法，请您耐心阅读。               |
|-------------------------------------------|
|    1.本程序不能代替正规加密软件加密重要信 |
|息,因此本程序仅适用于对加密要求较低的英文文|
|本文件以及纯英文文本。                     |
|    2.关于本程序的问题在此处不做过多叙述， |
|因此您可能需要进入帮助页面了解详细信息。   |
|    3.若您在使用程序时感到不满或是出现了问 |
|题，请向帮助文档中的联系方式发送邮件，您的 |
|建议将在一定时间后处理（我也不知道什么时候 |
|允许我处理那些东西）。                     |
|    4.此文档仅在第一次使用时显示，若您需要 |
|再次查看此文档，请在“read.txt”文档中查看   |
---------------------------------------------'''


def file_exist(file_name):
    try:
        file=open(file_name)
        file.close()
        return True
    except:
        return False

user_argv=argv
if len(user_argv)!=1:
    if user_argv[1] == "E":
        print(encryption(user_argv[2]))
    elif user_argv[1] == "D":
        print(decode(user_argv[2]))
    else:
        print("ERROR-未知的参数")
else:
    if file_exist("read.txt") == False:
        print(title)
        print(first_use_output)
        with open("read.txt",'w') as file:
            file.write(first_use_output)
        print("按下任意键开始使用")
        system("pause>nul")
        system("cls")
    while_run=True
    while while_run:
        print(title)
        print("|==========命令选择页面==========|")
        print("|      0.离开程序                |")
        print("|      1.执行单行明文加密        |")
        print("|      2.执行单行密文解密        |")
        print("|      3.执行文本文件加密        |")
        print("|      4.执行文本文件解密        |")
        print("|      5.查看程序指令帮助        |")
        print("|      6.查看程序关于信息        |")
        print("|================================|")
        choise=input("请您输入您想要进行的操作：")
        system("cls")
        if choise == '0':
            break
        print("======================================================")
        print("=   EAD（Encryption and Decode）文件加密与解密系统   =")
        print("======================================================")
        print()
        if choise == '1':
            user_input=input("键入想要您加密的密文：")
            print("您输入的文本加密如下："+encryption(user_input))
        elif choise == '2':
            user_input=input("键入想要您解密的密文：")
            print("您输入的文本解密如下："+decode(user_input))
        elif choise == '3':
            print("您希望加密哪一个文本文件？")
            file_name=input("请键入文件名称：")
            print("以下为您输入文件的加密结果。")
            with open(file_name,'r') as in_file:
                file_lines=in_file.readlines()
                for line in file_lines:
                    print(encryption(line))
            print("您是否希望将这些内容写入文件？")
            tof=input("\"是\" 或 \"否\"：")
            if tof == "是":
                file_name=input("请键入文件名称：")
                with open(file_name,'w') as out_file:
                    out_file.writelines(in_file.readline())
        elif choise == '4':
            print("您希望解密哪一个文本文件？")
            file_name=input("请键入文件名称：")
            print("以下为您输入文件的解密结果。")
            with open(file_name,'r') as in_file:
                file_lines=in_file.readlines()
                for line in file_lines:
                    print(decode(line))
            print("您是否希望将这些内容写入文件？")
            tof=input("\"是\" 或 \"否\"：")
            if tof == "是":
                file_name=input("请键入文件名称：")
                with open(file_name,'w') as out_file:
                    out_file.writelines(in_file.readlines())
        elif choise == '5':
            print(program_help)
            print()
        elif choise == '6':
            print(program_about)
            print()
        if while_run != False:
            print("按下任意键返回主页面")
            system("pause>nul")
            system("cls")
