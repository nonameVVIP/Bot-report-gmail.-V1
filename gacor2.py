import smtplib, time, random, os, re, uuid
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.utils import formataddr

# --- ANSI COLOR CODES ---
CYAN, GREEN, RED, YELLOW, WHITE, PURPLE, RESET, BOLD = "\033[1;36m", "\033[1;32m", "\033[1;31m", "\033[1;33m", "\033[1;37m", "\033[1;35m", "\033[0m", "\033[1m"

RECIPIENT = "support@whatsapp.com"

# --- FATAL NARRATIVES ---
FATAL_MESSAGES = [
    "I am reporting number +{target} for severe violation of community guidelines. Sharing harmful materials.",
    "Emergency report: +{target} is engaging in illegal activities and distributing dangerous content.",
    "This account +{target} is a risk to the community. Distributing prohibited and exploitative content. Ban now.",
    "Report: +{target} violates WhatsApp terms of service by sharing unauthorized harmful data."
]

def clear(): os.system('clear')

def banner():
    print(f"{PURPLE}{'='*55}{RESET}")
    print(f"{PURPLE}{BOLD}  ██████╗ ██████╗ ██╗  ██╗")
    print(f"  ██╔══██╗╚════██╗╚██╗██╔╝  {WHITE}VVIP SATURATION V16.3")
    print(f"  ██████╔╝ █████╔╝ ╚███╔╝   {CYAN}MODE: IP SAFETY GUARD")
    print(f"  ██╔══██╗ ╚═══██╗ ██╔██╗   {PURPLE}GHOST PROTOCOL")
    print(f"  ██║  ██║██████╔╝██╔╝ ██╗")
    print(f"  ╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝")
    print(f"{PURPLE}{'='*55}{RESET}")
    print(f"{WHITE}  AUTHOR         : {YELLOW}R3X (X3 SYSTEM){RESET}")
    print(f"{WHITE}  OWNER          : {YELLOW}NONAME VVIP{RESET}")
    print(f"{WHITE}  SUPPORT        : {YELLOW}PARTNER TIMER OUT{RESET}")
    print(f"{PURPLE}{'='*55}{RESET}")

def generate_dot_fake(email):
    if '@' not in email: return email
    username, domain = email.split('@')
    if 'gmail' in domain:
        chars = list(username)
        for i in range(len(chars) - 1):
            if random.choice([True, False]):
                chars[i] += '.'
        return "".join(chars) + "@" + domain
    return email

def execute_attack(user, passwd, target):
    try:
        user = "".join(user.split()).replace('\xa0', '')
        passwd = "".join(passwd.split()).replace('\xa0', '')
        target = re.sub(r'[^0-9]', '', target)
        
        fake_sender = generate_dot_fake(user)
        alias = f"Security Unit {random.randint(100, 999)}"
        
        msg = MIMEMultipart()
        msg['From'] = formataddr((alias, fake_sender))
        msg['To'] = RECIPIENT
        msg['Subject'] = f"VVIP-REPORT-{uuid.uuid4().hex[:8].upper()}"
        
        body = f"Notification,\n\n{random.choice(FATAL_MESSAGES).format(target=target)}\n\nRef-ID: {uuid.uuid4().hex[:12].upper()}"
        msg.attach(MIMEText(body, 'plain'))
        
        server = smtplib.SMTP('smtp.gmail.com', 587, timeout=30)
        server.starttls()
        server.login(user, passwd)
        server.sendmail(user, [RECIPIENT], msg.as_string())
        server.quit()
        return True, fake_sender
    except Exception as e: return False, str(e)

# --- START EXECUTION ---
clear()
banner()

TARGET_NUM = input(f"{YELLOW}[#] TARGET (62xxx) : {RESET}").strip()
SENDER_MAIL = input(f"{CYAN}[#] GMAIL SENDER   : {RESET}").strip()
SENDER_PASS = input(f"{CYAN}[#] APP PASSWORD   : {RESET}").strip()

if not TARGET_NUM or not SENDER_MAIL or not SENDER_PASS:
    print(f"\n{RED}[✘] DATA TIDAK LENGKAP!{RESET}"); exit()

print(f"\n{PURPLE}[*] INITIATING 100 SHOTS WITH IP SAFETY...{RESET}")
print(f"{PURPLE}{'-'*55}{RESET}")

for i in range(1, 101): # Loop 100 kali
    t_stamp = time.strftime("%H:%M:%S")
    
    # MODUL BARU: PEMBERITAHUAN GANTI IP SETIAP 10 LAPORAN
    if i > 1 and (i-1) % 10 == 0:
        print(f"\n{RED}{'!'*15} SECURITY ALERT {'!'*15}{RESET}")
        print(f"{YELLOW}[>] TOTAL TERKIRIM: {i-1} LAPORAN{RESET}")
        print(f"{WHITE}[!] AKTIFKAN MODE PESAWAT SELAMA 5 DETIK LALU MATIKAN LAGI.")
        print(f"{WHITE}[!] INI PENTING UNTUK MENGGANTI IP AGAR TIDAK TERDETEKSI SPAM.{RESET}")
        input(f"{GREEN}[#] TEKAN ENTER JIKA IP SUDAH BERGANTI...{RESET}")
        print(f"{PURPLE}{'-'*55}{RESET}")

    print(f"{WHITE}[{t_stamp}] [SHOT {i:03d}/100] {RESET}", end="", flush=True)
    
    success, info = execute_attack(SENDER_MAIL, SENDER_PASS, TARGET_NUM)
    
    if success:
        print(f"{GREEN}INJECTED {RESET}| {CYAN}{info}{RESET}")
    else:
        print(f"{RED}FAILED {RESET}| {info}")
        break
    
    # Jeda antar laporan normal
    time.sleep(random.randint(35, 50))

print(f"{PURPLE}{'='*55}{RESET}")
print(f"{GREEN}{BOLD}      MISSION ACCOMPLISHED - 100 REPORTS PROCESSED{RESET}")
print(f"{PURPLE}{'='*55}{RESET}")
