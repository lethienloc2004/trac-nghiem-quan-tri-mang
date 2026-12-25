import json

# Compile all 176 questions from the official test bank
questions = [
    {
        "id": 1,
        "question": "Từ \"NS\" trong công cụ mô phỏng mạng NS-3 là viết tắt của từ gì?",
        "options": [
            "Network Service",
            "Network Simulator",
            "Name Solution",
            "Network System"
        ],
        "answer": [1],
        "explanation": "NS-3 là viết tắt của Network Simulator 3, một phần mềm mô phỏng mạng phổ biến mã nguồn mở."
    },
    {
        "id": 2,
        "question": "Phương thức nào mà trong đó cả hai bên đều có thể đồng thời gửi dữ liệu đi:",
        "options": [
            "Simplex",
            "Half – duplex",
            "Full – duplex",
            "Phương thức khác"
        ],
        "answer": [2],
        "explanation": "Full-duplex (song công toàn phần) cho phép truyền và nhận dữ liệu đồng thời ở cả hai chiều."
    },
    {
        "id": 3,
        "question": "Đơn vị đo băng thông là:",
        "options": [
            "Byte/s",
            "Bit/s",
            "Byte/phút",
            "Bit/phút"
        ],
        "answer": [1],
        "explanation": "Đơn vị chuẩn đo băng thông trong mạng máy tính là bps (Bit per second - Bit/s)."
    },
    {
        "id": 4,
        "question": "Đâu không phải là một công cụ dùng mô phỏng mạng",
        "options": [
            "NS-3",
            "GNS 3",
            "Packet Tracer",
            "Telnet"
        ],
        "answer": [3],
        "explanation": "Telnet là giao thức truy cập và quản trị dòng lệnh từ xa, không phải công cụ mô phỏng mạng."
    },
    {
        "id": 5,
        "question": "Wireshark là phần mềm dùng để",
        "options": [
            "Mô phỏng hệ thống mạng",
            "Kiểm tra kết nối mạng",
            "Bắt gói tin",
            "Là phần mềm tường lửa"
        ],
        "answer": [2],
        "explanation": "Wireshark là công cụ phân tích và bắt gói tin mạng (Packet Sniffer / Analyzer) hàng đầu."
    },
    {
        "id": 6,
        "question": "Địa chỉ IP gồm bao nhiêu bit?",
        "options": [
            "16",
            "32",
            "48",
            "64"
        ],
        "answer": [1],
        "explanation": "Địa chỉ IPv4 gồm 32 bit, chia làm 4 octet (mỗi octet 8 bit)."
    },
    {
        "id": 7,
        "question": "Trong mô hình TCP/IP thì giao thức IP nằm ở tầng:",
        "options": [
            "Application",
            "Transport",
            "Internet",
            "Network Access"
        ],
        "answer": [2],
        "explanation": "Trong mô hình TCP/IP, IP nằm ở tầng Internet (tương đương tầng Network trong mô hình OSI)."
    },
    {
        "id": 8,
        "question": "Một mạng con lớp C mượn 2 bit để chia Subnet thì Subnet Mask sẽ là:",
        "options": [
            "255.255.224.0",
            "255.255.255.192",
            "255.255.255.240",
            "255.255.255.128"
        ],
        "answer": [1],
        "explanation": "Lớp C mặc định /24. Mượn thêm 2 bit thành /26: 128 + 64 = 192. Subnet Mask là 255.255.255.192."
    },
    {
        "id": 9,
        "question": "Địa chỉ nào sau đây là địa chỉ quảng bá (broadcast) của mạng 192.168.25.128/28:",
        "options": [
            "192.168.25.255",
            "192.168.25.141",
            "192.168.25.180",
            "192.168.25.143"
        ],
        "answer": [3],
        "explanation": "Prefix /28 có bước nhảy block size = 2^(32-28) = 16. Mạng 192.168.25.128 đến 128 + 15 = 143. Vậy broadcast là 192.168.25.143."
    },
    {
        "id": 10,
        "question": "Một mạng con lớp C mượn 5 bit để chia Subnet thì Subnet Mask sẽ là:",
        "options": [
            "255.255.224.0",
            "255.255.255.1",
            "255.255.255.248",
            "255.255.255.128"
        ],
        "answer": [2],
        "explanation": "Lớp C mượn 5 bit: 128 + 64 + 32 + 16 + 8 = 248. Subnet Mask là 255.255.255.248."
    },
    {
        "id": 11,
        "question": "Một mạng con lớp A mượn 21 bit để chia Subnet thì Subnet Mask sẽ là:",
        "options": [
            "255.255.224.0",
            "255..255.192.0",
            "255.255.248.0",
            "255.255.255.248"
        ],
        "answer": [3],
        "explanation": "Lớp A mặc định /8, mượn 21 bit thành /29 (8 + 21 = 29 bit). Octet cuối có 5 bit 1: 128+64+32+16+8 = 248. Mặt nạ: 255.255.255.248."
    },
    {
        "id": 12,
        "question": "Địa chỉ nào trong số những địa chỉ dưới đây là địa chỉ Broadcast của lớp C?",
        "options": [
            "190.12.253.255",
            "190.44.255.255",
            "221.218.253.255",
            "129.219.145.255"
        ],
        "answer": [2],
        "explanation": "Lớp C nằm trong khoảng từ 192.0.0.0 đến 223.255.255.255. Địa chỉ 221.218.253.255 bắt đầu bằng 221 (thuộc lớp C) và octet cuối 255 là broadcast."
    },
    {
        "id": 13,
        "question": "Số nhị phân nào dưới đây có giá trị là 164?",
        "options": [
            "10010010",
            "11000100",
            "10100100",
            "10101010"
        ],
        "answer": [2],
        "explanation": "164 = 128 + 32 + 4 -> 10100100 (nhị phân)."
    },
    {
        "id": 14,
        "question": "Giao thức nào dùng để tìm địa chỉ IP khi biết địa chỉ MAC của máy tính?",
        "options": [
            "TCP/IP",
            "DHCP",
            "ARP",
            "RARP"
        ],
        "answer": [3],
        "explanation": "RARP (Reverse ARP) dùng để tìm địa chỉ IP khi biết địa chỉ MAC."
    },
    {
        "id": 15,
        "question": "Địa chỉ IP nào sau đây không được dùng để kết nối trực tiếp trong mạng Internet:",
        "options": [
            "126.0.0.1",
            "192.168.1.1",
            "200.100.1.1",
            "Tất cả đều không được dùng cho kết nối trực tiếp trong mạng Internet"
        ],
        "answer": [1],
        "explanation": "192.168.1.1 là địa chỉ IP riêng (Private IP) thuộc dải 192.168.0.0/16, không định tuyến trực tiếp trên Internet."
    },
    {
        "id": 16,
        "question": "Trong mạng máy tính dùng giao thức TCP/IP và Subnet Mask là 255.255.255.224, hãy xác định địa chỉ broadcast của mạng nếu biết rằng một máy tính trong mạng có địa chỉ 192.168.1.1:",
        "options": [
            "192.168.1.31",
            "192.168.1.255",
            "192.168.1.15",
            "192.168.1.96"
        ],
        "answer": [0],
        "explanation": "Mask 255.255.255.224 (/27) có bước nhảy là 32 (256-224=32). Subnet chứa 192.168.1.1 là 192.168.1.0 đến 192.168.1.31. Broadcast là 192.168.1.31."
    },
    {
        "id": 17,
        "question": "Byte đầu tiên của một địa chỉ IP có dạng: 11011011. Vậy nó thuộc lớp nào:",
        "options": [
            "Lớp A",
            "Lớp B",
            "Lớp C",
            "Lớp D"
        ],
        "answer": [2],
        "explanation": "Byte bắt đầu bằng 110 thuộc lớp C (dải 192 - 223: 11000000 - 11011111)."
    },
    {
        "id": 18,
        "question": "Số nhị phân 01111100 có giá trị thập phân là:",
        "options": [
            "118",
            "120",
            "124",
            "126"
        ],
        "answer": [2],
        "explanation": "01111100 = 64 + 32 + 16 + 8 + 4 = 124."
    },
    {
        "id": 19,
        "question": "Lấy 1 địa chỉ lớp B để chia Subnet với Netmask 255.255.240.0, có bao nhiêu Subnets sử dụng được?",
        "options": [
            "2",
            "6",
            "16",
            "30"
        ],
        "answer": [2],
        "explanation": "Lớp B mặc định /16 (255.255.0.0). Netmask 255.255.240.0 có 240 = 11110000 (mượn 4 bit). Số subnet = 2^4 = 16."
    },
    {
        "id": 20,
        "question": "Một mạng lớp C cần chia thành 9 mạng con sử dụng Subnet Mask nào sau đây:",
        "options": [
            "255.255.255.224",
            "255.0.0.255",
            "255.224.255.0",
            "255.255.255.240"
        ],
        "answer": [3],
        "explanation": "Cần 9 mạng con thì 2^n >= 9 -> mượn ít nhất n = 4 bit (2^4 = 16). Octet cuối: 11110000 = 240. Subnet Mask là 255.255.255.240."
    },
    {
        "id": 21,
        "question": "Subnet Mask nào sau đây là hợp lệ:",
        "options": [
            "0.255.255.255",
            "0.0.0.255",
            "255.0.0.255",
            "255.255.255.0"
        ],
        "answer": [3],
        "explanation": "Subnet Mask hợp lệ phải là dãy các bit 1 liên tiếp rồi đến các bit 0 liên tiếp. 255.255.255.0 là /24 hợp lệ."
    },
    {
        "id": 22,
        "question": "Trong địa chỉ IP, có 5 lớp A, B, C, D, E. Lớp B là lớp có dãy địa chỉ:",
        "options": [
            "192.0.0.0 tới 223.255.255.255",
            "240.0.0.0 tới 255.255.255.255",
            "128.0.0.0 tới 191.255.255.255",
            "224.0.0.0 tới 239.255.255.255"
        ],
        "answer": [2],
        "explanation": "Lớp A: 1-126, Lớp B: 128.0.0.0 - 191.255.255.255, Lớp C: 192.0.0.0 - 223.255.255.255, Lớp D: 224-239, Lớp E: 240-255."
    },
    {
        "id": 23,
        "question": "Hãy chỉ ra địa chỉ IP của host không hợp lệ với Subnet Mask = 255.255.255.224",
        "options": [
            "222.81.22.104",
            "222.88.65.135",
            "222.81.56.130",
            "222.81.55.128"
        ],
        "answer": [3],
        "explanation": "Mask 255.255.255.224 (/27) có bước nhảy là 32. Các địa chỉ mạng là bội số của 32: 0, 32, 64, 96, 128,... Do đó 222.81.55.128 là Network ID nên không thể gán cho host."
    },
    {
        "id": 24,
        "question": "Cần chia mạng con thuộc Class B với mỗi Subnet có tối đa 500 host, phải dùng Subnet Mask:",
        "options": [
            "11111111.11111111.11111110.00000000",
            "11111111.11111111.11111111.00000000",
            "11111111.11111111.11111100.00000000",
            "11111111.11111111.11111111.11000000"
        ],
        "answer": [0],
        "explanation": "Số host tối đa 500 -> 2^h - 2 >= 500 -> h = 9 bit host. Prefix = 32 - 9 = 23 bit (/23). Dạng nhị phân: 11111111.11111111.11111110.00000000."
    },
    {
        "id": 25,
        "question": "Một mạng thuộc Class B với Subnet Mask là 255.255.252.0 có thể chia thành bao nhiêu Subnet?",
        "options": [
            "16",
            "32",
            "64",
            "128"
        ],
        "answer": [2],
        "explanation": "Lớp B mặc định /16. 252 ở octet thứ 3 = 11111100 (6 bit 1). Số Subnet = 2^6 = 64."
    },
    {
        "id": 26,
        "question": "Chỉ ra nút mạng cùng Subnet với nút mạng có IP 217.65.82.153 và Subnet Mask 255.255.255.248:",
        "options": [
            "217.65.82.156",
            "217.65.82.151",
            "217.65.82.152",
            "217.65.82.160"
        ],
        "answer": [0],
        "explanation": "Mask .248 (/29) có bước nhảy là 8 (256-248=8). 153 nằm trong subnet: 153 // 8 * 8 = 152. Dải từ 152 đến 159 (host: 153-158). Do đó 217.65.82.156 cùng subnet."
    },
    {
        "id": 27,
        "question": "Một mạng lớp B cần chia thành 9 mạng con, phải sử dụng Subnet Mask:",
        "options": [
            "255.255.224.0",
            "255.0.0.255",
            "255.255.240.0",
            "255.255.255.224"
        ],
        "answer": [2],
        "explanation": "Lớp B mặc định /16. Cần 9 subnet -> 2^4 = 16 >= 9. Mượn 4 bit ở octet 3: 11110000 = 240. Subnet Mask là 255.255.240.0."
    },
    {
        "id": 28,
        "question": "Một mạng con lớp C cần chứa 15 host, sử dụng Subnet Mask nào sau đây:",
        "options": [
            "255.255.255.224",
            "255.0.0.255",
            "255.255.255.240",
            "255.255.255.192"
        ],
        "answer": [0],
        "explanation": "Cần chứa 15 host: 2^h - 2 >= 15 -> h = 5 (2^5 - 2 = 30 >= 15). /27 -> Octet 4: 11100000 = 224. Subnet mask: 255.255.255.224."
    },
    {
        "id": 29,
        "question": "Địa chỉ nào sau đây là địa chỉ quảng bá của mạng 192.168.25.128/27",
        "options": [
            "192.168.25.255",
            "192.168.25.128",
            "192.168.25.159",
            "192.168.25.100"
        ],
        "answer": [2],
        "explanation": "Prefix /27 có bước nhảy là 32. Subnet 192.168.25.128 có địa chỉ broadcast là 128 + 31 = 159 (192.168.25.159)."
    },
    {
        "id": 30,
        "question": "Một mạng con lớp A mượn 5 bit để chia Subnet thì Subnet Mask sẽ là:",
        "options": [
            "255.255.255.248",
            "255.248.255.255",
            "255.248.255.0",
            "255.248.0.0"
        ],
        "answer": [3],
        "explanation": "Lớp A mượn 5 bit ở octet thứ hai: 11111000 = 248. Subnet Mask là 255.248.0.0."
    },
    {
        "id": 31,
        "question": "Cho địa chỉ IP 192.168.25.91/26, số mạng con và số host tối đa của mỗi mạng con sẽ là:",
        "options": [
            "62 và 4",
            "4 và 62",
            "4 và 64",
            "64 và 4"
        ],
        "answer": [1],
        "explanation": "Lớp C (/24) chia với /26: mượn 2 bit -> số subnet = 2^2 = 4. Số host mỗi subnet = 2^(32-26) - 2 = 62."
    },
    {
        "id": 32,
        "question": "Địa chỉ IP nào thuộc lớp B",
        "options": [
            "127.160.73.114",
            "192.160.19.25",
            "126.160.158.19",
            "191.160.9.134"
        ],
        "answer": [3],
        "explanation": "Lớp B có octet đầu tiên từ 128 đến 191. 191.160.9.134 thuộc lớp B."
    },
    {
        "id": 33,
        "question": "Địa chỉ IP nào thuộc lớp C",
        "options": [
            "191.160.73.14",
            "223.160.9.25",
            "224.160.58.19",
            "190.160.9.34"
        ],
        "answer": [1],
        "explanation": "Lớp C có octet đầu tiên từ 192 đến 223. 223.160.9.25 thuộc lớp C."
    },
    {
        "id": 34,
        "question": "Địa chỉ IP nào thuộc lớp A",
        "options": [
            "190.16.73.114",
            "127.116.39.25",
            "126.160.158.19",
            "128.115.91.34"
        ],
        "answer": [2],
        "explanation": "Lớp A có dải địa chỉ từ 1 đến 126. 126.160.158.19 thuộc lớp A (dải 127 dùng cho loopback)."
    },
    {
        "id": 35,
        "question": "Trong các địa chỉ sau, chọn địa chỉ không nằm cùng đường mạng với các địa chỉ còn lại:",
        "options": [
            "203.29.100.100/255.255.255.240",
            "203.29.100.110/255.255.255.240",
            "203.29.103.113/255.255.255.240",
            "203.29.100.98/255.255.255.240"
        ],
        "answer": [2],
        "explanation": "Địa chỉ 203.29.103.113 có octet thứ ba là 103 (khác với 100 của các địa chỉ còn lại)."
    },
    {
        "id": 36,
        "question": "Địa chỉ nào sau đây là địa chỉ broadcast của mạng lớp B là",
        "options": [
            "14.255.255.255",
            "149.6.255.255",
            "149.6.7.255",
            "Tất cả đều sai"
        ],
        "answer": [1],
        "explanation": "149 thuộc lớp B (128-191). Mạng lớp B có mask mặc định /16 (2 byte host là 255.255). Do đó broadcast là 149.6.255.255."
    },
    {
        "id": 37,
        "question": "Khi ping địa chỉ thanhdo.edu.vn, được kết quả như hình dưới. Cho biết ý nghĩa của thông số time",
        "image": "images/page_6_img_1_31.png",
        "options": [
            "Là thời gian tính từ lúc gói tin được gửi đi đến khi gói tin tới máy đích",
            "Là thời gian tính từ lúc máy đích gửi gói tin phản hồi tới khi gói tin tới máy nguồn",
            "Là thời gian tính từ lúc máy nguồn gửi gói tin tới khi nó nhận được gói tin phản hồi",
            "Là thời gian tính từ lúc gói tin được gửi đi tới khi nó tới 1 node mạng trung gian trên đường truyền"
        ],
        "answer": [2],
        "explanation": "Thông số 'time' (Round Trip Time - RTT) trong lệnh ping đo tổng thời gian từ khi máy nguồn gửi echo request đến khi nhận được echo reply từ máy đích."
    },
    {
        "id": 38,
        "question": "Khi ping địa chỉ thanhdo.edu.vn, được kết quả như hình dưới. Cho biết ý nghĩa của thông số TTL",
        "image": "images/page_6_img_1_31.png",
        "options": [
            "Là thời gian tính từ lúc máy nguồn gửi gói tin tới khi nó nhận được gói tin phản hồi",
            "Thể hiện số node mạng lớp 3 mà gói tin phải đi qua",
            "Là một số cố định thể hiện băng thông đường truyền",
            "Thể hiện độ trễ của gói tin"
        ],
        "answer": [1],
        "explanation": "TTL (Time To Live) giảm 1 sau mỗi router (thiết bị lớp 3) đi qua, thể hiện gián tiếp số node mạng layer 3 mà gói tin đi qua."
    },
    {
        "id": 39,
        "question": "Trong HEADER của IP PACKET có chứa:",
        "options": [
            "Source and Destination addresses",
            "Source address",
            "Không chứa địa chỉ nào cả",
            "Destination address"
        ],
        "answer": [0],
        "explanation": "IP Header luôn chứa cả địa chỉ IP nguồn (Source IP) và địa chỉ IP đích (Destination IP)."
    },
    {
        "id": 40,
        "question": "Tầng nào trong mô hình TCP/IP đóng gói dữ liệu kèm theo IP HEADER?",
        "options": [
            "Layer 3",
            "Layer 4",
            "Layer 1",
            "Layer 2"
        ],
        "answer": [0],
        "explanation": "Tầng 3 (Tầng Mạng / Internet Layer) đóng gói IP Header vào Packet."
    },
    {
        "id": 41,
        "question": "Địa chỉ IP nào sau đây là hợp lệ:",
        "options": [
            "192.168.1.2",
            "Các phương án khác đều đúng",
            "255.255.255.254",
            "10.20.30.40"
        ],
        "answer": [1],
        "explanation": "Cả 192.168.1.2, 255.255.255.254 và 10.20.30.40 đều có 4 octet nằm trong khoảng 0-255 nên cú pháp đều hợp lệ."
    },
    {
        "id": 42,
        "question": "Lệnh PING dùng để:",
        "options": [
            "Kiểm tra các máy tính có đĩa cứng hay không",
            "Các phương án khác đều đúng",
            "Kiểm tra các máy tính có hoạt động tốt hay không",
            "Kiểm tra các máy tính trong mạng có liên thông không"
        ],
        "answer": [3],
        "explanation": "Lệnh PING dùng giao thức ICMP để kiểm tra tính liên thông giữa các thiết bị mạng."
    },
    {
        "id": 43,
        "question": "Lệnh nào sau đây cho biết địa chỉ IP của máy tính:",
        "options": [
            "IP",
            "FTP",
            "IPCONFIG",
            "TCP_IP"
        ],
        "answer": [2],
        "explanation": "Trên hệ điều hành Windows, lệnh `ipconfig` hiển thị cấu hình mạng và địa chỉ IP của máy tính."
    },
    {
        "id": 44,
        "question": "Trong mạng máy tính dùng giao thức TCP/IP và đều dùng Subnet Mask là 255.255.255.240 thì cặp máy tính nào sau đây liên thông?",
        "options": [
            "192.1.1.254 và 192.1.100.234",
            "192.168.1.1 và 192.168.1.254",
            "192.1.1.247 và 192.1.1.254",
            "172.168.11.1 và 192.168.1.254"
        ],
        "answer": [2],
        "explanation": "Mask .240 (/28) có bước nhảy là 16. Subnet cuối từ 240 đến 255 chứa các host từ 241 đến 254. Do đó 192.1.1.247 và 192.1.1.254 cùng subnet nên liên thông."
    },
    {
        "id": 45,
        "question": "Cho một mạng máy tính gồm 14 máy. Hỏi cần sử dụng tối thiểu bao nhiêu bit của phần máy để ấn định địa chỉ IP cho tất cả các máy tính trong mạng một cách hiệu quả?",
        "options": [
            "6 bit",
            "5 bit",
            "3 bit",
            "4 bit"
        ],
        "answer": [3],
        "explanation": "2^h - 2 >= 14 -> Với h = 4 bit: 2^4 - 2 = 14 máy. Vậy cần tối thiểu 4 bit."
    },
    {
        "id": 46,
        "question": "Lệnh Ping sử dụng giao thức nào sau đây?",
        "options": [
            "ARP.",
            "ICMP",
            "RARP.",
            "FTP."
        ],
        "answer": [1],
        "explanation": "Lệnh Ping gửi các gói tin ICMP Echo Request và nhận ICMP Echo Reply."
    },
    {
        "id": 47,
        "question": "Địa chỉ nào bên dưới là địa chỉ loopback?",
        "options": [
            "172.0.0.1",
            "169.254.0.1",
            "203.100.60.1",
            "127.0.0.1"
        ],
        "answer": [3],
        "explanation": "127.0.0.1 (dải 127.0.0.0/8) là địa chỉ loopback cục bộ của máy."
    },
    {
        "id": 48,
        "question": "Dữ liệu truyền từ máy tính A đến máy tính B phải trải qua quá trình nào sau đây?",
        "options": [
            "Nén và đóng gói dữ liệu.",
            "Kiểm tra dữ liệu.",
            "Lọc dữ liệu.",
            "Phân tích dữ liệu."
        ],
        "answer": [0],
        "explanation": "Dữ liệu truyền đi phải qua quá trình đóng gói dữ liệu (Encapsulation) từ tầng ứng dụng xuống tầng vật lý."
    },
    {
        "id": 49,
        "question": "Đơn vị dữ liệu tại tầng application là?",
        "options": [
            "Frame.",
            "Segment.",
            "Packet.",
            "Data."
        ],
        "answer": [3],
        "explanation": "PDU tại tầng ứng dụng (Application Layer) được gọi là Data."
    },
    {
        "id": 50,
        "question": "Cho địa chỉ IP 192.168.1.32/27. Dãy địa chỉ IP có thể gán cho máy tính là?",
        "options": [
            "192.168.1.32 – 192.168.1.64",
            "192.168.1.33 – 192.168.1.62",
            "192.168.1.32 – 192.168.1.62",
            "192.168.1.33 – 192.168.1.63"
        ],
        "answer": [1],
        "explanation": "Mạng 192.168.1.32/27 có bước nhảy là 32 -> Network ID là .32, Broadcast là .63. Dải host gán được cho máy tính là từ .33 đến .62."
    },
    {
        "id": 51,
        "question": "Cho biết địa broadcast trong mạng 192.168.1.128/26?",
        "options": [
            "192.168.1.191",
            "192.168.1.193",
            "192.168.1.192",
            "192.168.1.190"
        ],
        "answer": [0],
        "explanation": "/26 có bước nhảy 64. Subnet 192.168.1.128 có broadcast là 128 + 63 = 191 (192.168.1.191)."
    },
    {
        "id": 52,
        "question": "DHCP dùng để?",
        "options": [
            "Truy cập web.",
            "Phân giải tên miền.",
            "Gửi thư điện tử.",
            "Cấp phát IP động."
        ],
        "answer": [3],
        "explanation": "DHCP (Dynamic Host Configuration Protocol) dùng để tự động cấp phát địa chỉ IP động và thông số mạng cho máy trạm."
    },
    {
        "id": 53,
        "question": "Các dịch vụ, ứng dụng mạng thường sử dụng các cổng dịch vụ nằm trong dải nào?",
        "options": [
            "0 đến 255",
            "0 đến 1023",
            "1024 đến 49151",
            "49152 đến 65535"
        ],
        "answer": [1],
        "explanation": "Dải cổng 0 - 1023 là Well-Known Ports dành cho các dịch vụ hệ thống phổ biến (HTTP 80, HTTPS 443, DNS 53, FTP 21,...)."
    },
    {
        "id": 54,
        "question": "Phát biểu nào đúng về layer 3",
        "options": [
            "Là lớp vật lý",
            "Được sử dụng cho việc tìm đường",
            "Chỉ được sử dụng trong mạng cục bộ",
            "Được sử dụng cho việc chuyển tiếp gói tin giữa các máy tính trong mạng LAN"
        ],
        "answer": [1],
        "explanation": "Tầng 3 (Network Layer) chịu trách nhiệm định tuyến và tìm đường đi tốt nhất cho gói tin qua các mạng."
    },
    {
        "id": 55,
        "question": "Đâu là dải Private IP",
        "options": [
            "10.0.0.0 to 10.255.255.255",
            "200.100.50.0 to 200.100.25.255",
            "150.150.0.0 to 150.150.255.255",
            "127.16.0.0 to 127.31.255.255"
        ],
        "answer": [0],
        "explanation": "Theo chuẩn RFC 1918, dải Private IP lớp A là 10.0.0.0 đến 10.255.255.255 (/8)."
    },
    {
        "id": 56,
        "question": "Đâu là dải Private IP",
        "options": [
            "172.16.0.0 to 172.31.255.255",
            "200.100.50.0 to 200.100.25.255",
            "150.150.0.0 to 150.150.255.255",
            "127.16.0.0 to 127.31.255.255"
        ],
        "answer": [0],
        "explanation": "Theo chuẩn RFC 1918, dải Private IP lớp B là 172.16.0.0 đến 172.31.255.255 (/12)."
    },
    {
        "id": 57,
        "question": "Đâu là dải Private IP",
        "options": [
            "192.168.0.0 to 192.168.255.255",
            "200.100.50.0 to 200.100.25.255",
            "150.150.0.0 to 150.150.255.255",
            "127.16.0.0 to 127.31.255.255"
        ],
        "answer": [0],
        "explanation": "Theo chuẩn RFC 1918, dải Private IP lớp C là 192.168.0.0 đến 192.168.255.255 (/16)."
    },
    {
        "id": 58,
        "question": "Dịch vụ nào cho phép tham chiếu host bằng tên thay cho việc dùng địa chỉ IP khi duyệt Internet",
        "options": [
            "DHCP",
            "DNS",
            "HTTP",
            "FTP"
        ],
        "answer": [1],
        "explanation": "DNS (Domain Name System) chuyển đổi tên miền sang địa chỉ IP và ngược lại."
    },
    {
        "id": 59,
        "question": "Hub là thiết bị hoạt động ở tầng nào của mô hình OSI:",
        "options": [
            "Tầng Vật lý",
            "Tầng Data Link",
            "Tầng Transport",
            "Tầng Network"
        ],
        "answer": [0],
        "explanation": "Hub hoạt động ở Tầng 1 - Tầng Vật lý (Physical Layer), chỉ đơn thuần lặp lại tín hiệu điện tín."
    },
    {
        "id": 60,
        "question": "Switch là thiết bị hoạt động ở tầng nào của mô hình OSI:",
        "options": [
            "Tầng Vật lý",
            "Tầng Data Link",
            "Tầng Transport",
            "Tầng Network"
        ],
        "answer": [1],
        "explanation": "Switch chuẩn hoạt động ở Tầng 2 - Tầng Liên kết dữ liệu (Data Link Layer), chuyển tiếp dựa trên địa chỉ MAC."
    },
    {
        "id": 61,
        "question": "Router là thiết bị hoạt động ở tầng nào của mô hình OSI:",
        "options": [
            "Tầng Vật lý",
            "Tầng Data Link",
            "Tầng Transport",
            "Tầng Network"
        ],
        "answer": [3],
        "explanation": "Router hoạt động ở Tầng 3 - Tầng Mạng (Network Layer), định tuyến dựa trên địa chỉ IP."
    },
    {
        "id": 62,
        "question": "Phương tiện vật lý nào cho tỉ lệ lỗi ít nhất khi truyền tín hiệu",
        "options": [
            "Cáp đồng trục dày",
            "Cáp quang",
            "Cáp xoắn có vỏ bọc chống nhiễu",
            "Truyền dẫn không dây"
        ],
        "answer": [1],
        "explanation": "Cáp quang sử dụng ánh sáng truyền trong sợi thủy tinh, không bị nhiễu điện từ nên cho tỉ lệ lỗi thấp nhất."
    },
    {
        "id": 63,
        "question": "Độ dài tối đa cho phép khi sử dụng dây cáp mạng UTP là bao nhiêu mét?",
        "options": [
            "80",
            "100",
            "150",
            "500"
        ],
        "answer": [1],
        "explanation": "Theo chuẩn Ethernet IEEE 802.3, chiều dài tối đa của đoạn cáp xoắn đôi UTP là 100 mét."
    },
    {
        "id": 64,
        "question": "Để kết nối trực tiếp hai máy tính với nhau ta có thể dùng:",
        "options": [
            "Crossover – Cable",
            "Rollover Cable",
            "Straight Cable",
            "Không có loại nào"
        ],
        "answer": [0],
        "explanation": "Kết nối hai thiết bị cùng loại (PC với PC) truyền thống sử dụng cáp chéo (Crossover Cable)."
    },
    {
        "id": 65,
        "question": "Nếu 4 PCs kết nối với nhau thông qua HUB, cần bao nhiêu địa chỉ IP cho 5 thiết bị mạng này?",
        "options": [
            "5",
            "4",
            "2",
            "1"
        ],
        "answer": [1],
        "explanation": "Hub là thiết bị tầng 1 không cần địa chỉ IP. Chỉ có 4 PC cần địa chỉ IP, vậy cần 4 IP."
    },
    {
        "id": 66,
        "question": "Thiết bị mạng nào dùng để nối các mạng?",
        "options": [
            "Hub",
            "Repeater",
            "Switch",
            "Router"
        ],
        "answer": [3],
        "explanation": "Router (bộ định tuyến) là thiết bị kết nối các mạng khác nhau (liên mạng)."
    },
    {
        "id": 67,
        "question": "Địa chỉ MAC (Mac address) là:",
        "options": [
            "Địa chỉ lớp 3 được Router xử lý định tuyến",
            "Được phân phát bởi giao thức DHCP",
            "Có thể thay đổi bằng Properties của Windows",
            "Địa chỉ lớp 2 được gắn cứng vào Card mạng"
        ],
        "answer": [3],
        "explanation": "Địa chỉ MAC là địa chỉ vật lý tầng 2 (Data Link), được nhà sản xuất gắn cứng (burn-in) vào ROM của Card mạng."
    },
    {
        "id": 68,
        "question": "Khả năng định tuyến được thực hiện bởi thiết bị:",
        "options": [
            "Switch",
            "Hub",
            "NIC",
            "Router"
        ],
        "answer": [3],
        "explanation": "Router thực hiện chức năng định tuyến gói tin giữa các mạng máy tính."
    },
    {
        "id": 69,
        "question": "Tìm phát biểu sai trong các phát biểu sau đây",
        "options": [
            "Các mạng có dây kết nối với nhau bằng cáp xoắn đôi, cáp đồng trục, cáp quang,… Nó có thể kết nối các máy tính, tivi để tạo thành mạng",
            "Các mạng có dây không có khả năng thực hiện các kết nối ở mọi thời điểm, mọi nơi",
            "Các mạng không dây kết nối với nhau bằng sóng rađiô, các bức xạ hồng ngoại hay sóng truyền qua vệ tinh thông qua các điểm truy cập không dây WAP. Nó có thể kết nối các máy tính, điện thoại di động để tạo thành mạng",
            "Vùng phủ sóng của mạng không dây không bị hạn chế"
        ],
        "answer": [3],
        "explanation": "Phát biểu 'Vùng phủ sóng của mạng không dây không bị hạn chế' là SAI vì sóng vô tuyến bị giới hạn khoảng cách và vật cản."
    },
    {
        "id": 70,
        "question": "Chọn định nghĩa ĐÚNG về địa chỉ MAC:",
        "options": [
            "Được ghi sẵn trên card mạng (NIC)",
            "Do người quản trị mạng khai báo",
            "Tất cả đều đúng",
            "Tất cả đều sai"
        ],
        "answer": [0],
        "explanation": "Địa chỉ MAC là địa chỉ vật lý được nhà sản xuất ghi sẵn (hardcoded) trên card mạng NIC."
    },
    {
        "id": 71,
        "question": "Router là 1 thiết bị dùng để:",
        "options": [
            "Định tuyến giữa các mạng",
            "Lọc các gói tin dư thừa",
            "Mở rộng một hệ thống mạng",
            "Cả 3 đều đúng"
        ],
        "answer": [3],
        "explanation": "Router có thể định tuyến lưu lượng, lọc các gói tin thừa và mở rộng hệ thống mạng kết nối."
    },
    {
        "id": 72,
        "question": "Môi trường truyền tin thông thường trong mạng máy tính là:",
        "options": [
            "Các loại cáp như: UTP, STP, cáp điện thoại,...",
            "Cáp quang, sóng điện từ,...",
            "Tất cả môi trường đang nêu",
            "Cáp đồng trục, cáp xoắn, cáp quang"
        ],
        "answer": [2],
        "explanation": "Mạng máy tính truyền tin qua cả môi trường hữu tuyến (cáp đồng, cáp quang) và vô tuyến (sóng điện từ, radio)."
    },
    {
        "id": 73,
        "question": "Router sử dụng lệnh nào để kiểm tra đường đi tới một máy chủ?",
        "options": [
            "traceroute address",
            "tracert address",
            "ssh address",
            "telnet address"
        ],
        "answer": [0],
        "explanation": "Trên thiết bị Cisco Router, lệnh kiểm tra đường đi là `traceroute` (trên Windows mới là `tracert`)."
    },
    {
        "id": 74,
        "question": "Cho hình dưới\n\nMáy tính A đang kiểm tra kết nối tới một địa chỉ khác, hãy cho biết Default Gateway của A?",
        "image": "images/page_11_img_1_43.jpeg",
        "options": [
            "172.16.182.1",
            "192.168.1.1",
            "10.16.176.1",
            "172.16.1.1"
        ],
        "answer": [0],
        "explanation": "Hop đầu tiên (hop 1: 172.16.182.1) trên kết quả tracert từ máy tính chính là Default Gateway của máy tính đó."
    },
    {
        "id": 75,
        "question": "Router A hiện không có file hệ điều hành. Hỏi: Trình tự tải hệ điều hành của Router A là gì?",
        "options": [
            "Flash, NVRAM, ROM",
            "Flash, TFTP server, ROM",
            "ROM, NVRAM, TFTP server",
            "TFTP server, Flash, NVRAM"
        ],
        "answer": [1],
        "explanation": "Thứ tự tìm kiếm IOS của router Cisco: đầu tiên tìm trong Flash, nếu không thấy sẽ tìm qua TFTP server, cuối cùng chạy Mini-IOS/ROMmon trong ROM."
    },
    {
        "id": 76,
        "question": "Cho biết trình tự khởi động bình thường của Router",
        "options": [
            "ROM => Flash => NVRAM",
            "NVRAM => ROM => Flash",
            "NVRAM => Flash => ROM",
            "ROM => NVRAM => Flash"
        ],
        "answer": [0],
        "explanation": "Khởi động bình thường: Chạy POST trong ROM -> Nạp IOS từ Flash -> Tải file cấu hình startup-config từ NVRAM."
    },
    {
        "id": 77,
        "question": "Phát biểu nào sau đây về bộ nhớ Flash là sai",
        "options": [
            "Bộ nhớ Flash có thể xóa được, lập trình lại được",
            "Bộ nhớ Flash lưu trữ file cấu hình của Router",
            "Bộ nhớ Flash không bị mất thông tin khi mất điện hoặc tắt máy",
            "Bộ nhớ Flash lưu trữ hệ điều hành của Router"
        ],
        "answer": [1],
        "explanation": "File cấu hình của Router được lưu trữ trong NVRAM (startup-config) hoặc RAM (running-config), không phải trong Flash. Flash dùng lưu hệ điều hành IOS."
    },
    {
        "id": 78,
        "question": "Phát biểu nào sau đây về bộ nhớ RAM là sai?",
        "options": [
            "Bộ nhớ RAM lưu trữ file startup-config",
            "Bộ nhớ RAM lưu trữ file running-config",
            "Bộ nhớ RAM bị mất dữ liệu khi tắt máy hoặc khởi động lại",
            "Bộ nhớ RAM lưu trữ bảng định tuyến"
        ],
        "answer": [0],
        "explanation": "File startup-config được lưu trong NVRAM, không phải RAM. RAM lưu running-config."
    },
    {
        "id": 79,
        "question": "Phát biểu nào sau đây về bộ nhớ NVRAM là sai?",
        "options": [
            "Bộ nhớ NVRAM không bị mất dữ liệu khi tắt máy hoặc khởi động lại",
            "Bộ nhớ NVRAM là viết tắt của Nonvolatile RAM",
            "Bộ nhớ NVRAM lưu trữ file startup-config",
            "Bộ nhớ NVRAM lưu trữ file running-config"
        ],
        "answer": [3],
        "explanation": "running-config được lưu trong RAM tạm thời. NVRAM lưu file cấu hình khởi động startup-config."
    },
    {
        "id": 80,
        "question": "Phát biểu nào về Setup Mode là sai?",
        "options": [
            "Setup mode cho phép người quản trị thực hiện cấu hình cho Router",
            "Setup mode được sử dụng khi Router chưa có thông tin cấu hình",
            "Setup mode là chế độ cấu hình cao nhất của Router",
            "Setup mode cho phép người quản trị cấu hình mà không cần dùng lệnh"
        ],
        "answer": [2],
        "explanation": "Setup mode chỉ là chế độ hỏi đáp cấu hình cơ bản lần đầu, không phải chế độ cấu hình cao nhất."
    },
    {
        "id": 81,
        "question": "Khi gõ 1 lệnh mà router xuất hiện dòng \"Translating .... domain server 255.255.255.255\". Quá trình này có thể mất thời gian, bạn nên làm gì để hủy quá trình này",
        "options": [
            "Bấm tổ hợp phím Ctrl + C",
            "Bấm tổ hợp phím Ctrl + Shift + Z",
            "Bấm tổ hợp phím Ctrl + Shift + 6",
            "Bấm tổ hợp phím Ctrl + Z"
        ],
        "answer": [2],
        "explanation": "Tổ hợp phím Ctrl + Shift + 6 ngắt quá trình DNS broadcast / lệnh đang treo trên thiết bị Cisco."
    },
    {
        "id": 82,
        "question": "Thiết bị mạng nào làm giảm bớt sự va chạm (collisions)?",
        "options": [
            "Switch",
            "Hub",
            "Các phương án khác đều đúng",
            "NIC"
        ],
        "answer": [0],
        "explanation": "Mỗi cổng trên Switch là một Collision Domain riêng biệt, giúp chia nhỏ và giảm bớt xung đột va chạm."
    },
    {
        "id": 83,
        "question": "Phần nào trong địa chỉ IP được ROUTER sử dụng khi tìm đường đi?",
        "options": [
            "Router address (địa chỉ của ROUTER)",
            "Network address (địa chỉ mạng)",
            "FDDI",
            "Host address"
        ],
        "answer": [1],
        "explanation": "Router tra cứu bảng định tuyến dựa trên Network address (địa chỉ mạng đích) để chuyển tiếp gói tin."
    },
    {
        "id": 84,
        "question": "Thiết bị mạng nào sau đây là không thể thiếu được trong mạng Internet (là thành phần cơ bản tạo lên mạng Internet)",
        "options": [
            "Router",
            "Hub",
            "Switch",
            "Brigde"
        ],
        "answer": [0],
        "explanation": "Internet là mạng của các mạng kết nối với nhau, router là thiết bị định tuyến liên kết các mạng độc lập đó."
    },
    {
        "id": 85,
        "question": "Hub, Repeater hoạt động tại tầng?",
        "options": [
            "Mạng (Network)",
            "Liên kết dữ liệu (Data-link).",
            "Vật lý (Physical).",
            "Giao vận (Transport)."
        ],
        "answer": [2],
        "explanation": "Hub và Repeater hoạt động ở Tầng 1 - Tầng Vật lý (Physical Layer) của mô hình OSI."
    },
    {
        "id": 86,
        "question": "Repeater dùng để làm gì?",
        "options": [
            "Mã hóa dữ liệu",
            "Khuếch đại tín hiệu.",
            "Chống nghẽn mạng.",
            "Lọc dữ liệu."
        ],
        "answer": [1],
        "explanation": "Repeater nhận tín hiệu bị suy hao do đường truyền xa, khuếch đại và tái tạo lại tín hiệu để truyền tiếp."
    },
    {
        "id": 87,
        "question": "Thiết bị nào cho phép 2 máy tính ở 2 mạng khác nhau giao tiếp được với nhau",
        "options": [
            "Switch",
            "Router",
            "Brige",
            "Hub"
        ],
        "answer": [1],
        "explanation": "Hai máy tính ở hai đường mạng khác nhau (khác Network ID) muốn liên lạc bắt buộc phải đi qua Router."
    },
    {
        "id": 88,
        "question": "Kiểu mạng nào sẽ hoạt động nếu không có máy tính nào đóng vai trò server trong mạng?",
        "options": [
            "Mainframe",
            "Client – Server",
            "Peer to peer",
            "Centralized"
        ],
        "answer": [2],
        "explanation": "Mạng ngang hàng (Peer-to-Peer - P2P) các máy tính có vai trò bình đẳng vừa là client vừa là server."
    },
    {
        "id": 89,
        "question": "Cho mô hình sau. Giả định rằng tất cả các thiết bị đang có cấu hình mặc định. Hỏi phải dùng bao nhiêu địa chỉ mạng cho hệ thống mạng này",
        "image": "images/page_13_img_1_51.jpeg",
        "options": [
            "1",
            "3",
            "2",
            "5"
        ],
        "answer": [1],
        "explanation": "Hệ thống có 3 mạng con: LAN bên trái Router 1, LAN bên phải Router 2, và mạng WAN nối giữa 2 Router."
    },
    {
        "id": 90,
        "question": "Một Hub tốc độ 100Mbps có 12 cổng thì tốc độ của mỗi cổng sẽ là",
        "options": [
            "Tối đa 100Mbps khi chỉ có một máy tính cắm vào Hub",
            "Tối đa 100Mbps khi có 10 máy tính cắm vào Hub",
            "Tối thiểu 8.3Mbps khi có 12 máy tính cắm vào Hub",
            "Tối thiểu 100Mbps khi chỉ có một máy tính cắm vào Hub"
        ],
        "answer": [0],
        "explanation": "Hub chia sẻ băng thông (shared bandwidth). Băng thông 100Mbps chỉ đạt tối đa cho 1 cổng khi chỉ có duy nhất 1 máy tính truyền dữ liệu."
    },
    {
        "id": 91,
        "question": "Để kết nối từ máy tính đến router, ta có thể dùng:",
        "options": [
            "Cáp chéo (Cross - Cable)",
            "Rollover Cable",
            "Cáp thẳng ( Straight Cable)",
            "Không có loại nào"
        ],
        "answer": [0],
        "explanation": "Cổng Ethernet của PC và Router cùng là thiết bị DTE/truyền nhận trên cùng chân pin chuẩn, nên dùng cáp chéo (Crossover)."
    },
    {
        "id": 92,
        "question": "Để kết nối từ switch đến router, ta có thể dùng:",
        "options": [
            "Cáp chéo (Cross - Cable)",
            "Rollover Cable",
            "Cáp thẳng ( Straight Cable)",
            "Không có loại nào"
        ],
        "answer": [2],
        "explanation": "Switch và Router là hai thiết bị khác tầng chuẩn trong kiến trúc nên kết nối bằng cáp thẳng (Straight Cable)."
    },
    {
        "id": 93,
        "question": "Để kết nối từ switch đến máy tính, ta có thể dùng:",
        "options": [
            "Cáp chéo (Cross - Cable)",
            "Rollover Cable",
            "Cáp thẳng ( Straight Cable)",
            "Không có loại nào"
        ],
        "answer": [2],
        "explanation": "Kết nối từ Switch đến Máy tính sử dụng cáp thẳng (Straight Cable)."
    },
    {
        "id": 94,
        "question": "Để kết nối từ router đến router, ta có thể dùng:",
        "options": [
            "Cáp console",
            "Rollover Cable",
            "Cáp thẳng ( Straight Cable)",
            "Cáp serial"
        ],
        "answer": [3],
        "explanation": "Kết nối giữa hai router qua cổng Serial WAN sử dụng cáp Serial (DTE/DCE)."
    },
    {
        "id": 95,
        "question": "Để kết nối từ router đến router, ta có thể dùng:",
        "options": [
            "Cáp console",
            "Rollover Cable",
            "Cáp thẳng ( Straight Cable)",
            "Cáp chéo (Crossover cable)"
        ],
        "answer": [3],
        "explanation": "Nếu kết nối router với router qua cổng Ethernet thì sử dụng cáp chéo (Crossover cable)."
    },
    {
        "id": 96,
        "question": "Nếu 4 PCs kết nối với nhau thông qua SWITCH thì cần bao nhiêu địa chỉ IP cho 5 thiết bị mạng này?",
        "options": [
            "1",
            "2",
            "4",
            "5"
        ],
        "answer": [2],
        "explanation": "Switch layer 2 hoạt động bằng địa chỉ MAC không cần gán IP để chuyển tiếp mạng thường. Chỉ cần 4 IP cho 4 PCs."
    },
    {
        "id": 97,
        "question": "Nếu 4 PCs và 1 router kết nối với nhau thông qua SWITCH thì cần bao nhiêu địa chỉ IP cho 6 trang thiết bị mạng này?",
        "options": [
            "1",
            "2",
            "4",
            "5"
        ],
        "answer": [3],
        "explanation": "4 PCs cần 4 IP + 1 cổng router cần 1 IP làm Default Gateway = 5 địa chỉ IP (Switch không cần IP)."
    },
    {
        "id": 98,
        "question": "Một mạng 132.107.4.0/24 được broadcast bởi một router neighbor từ với giao thức RIP và IGRP. Bạn cũng có thêm một tuyến đường tĩnh cho 132.107.4.0/24. Tuyến đường sẽ được sử dụng để chuyển tiếp lưu lượng truy cập?",
        "options": [
            "The IGRP route",
            "The RIP route",
            "The static route",
            "Tất cả các tùy chọn"
        ],
        "answer": [2],
        "explanation": "Định tuyến tĩnh (Static Route) có Administrative Distance (AD = 1) nhỏ nhất so với IGRP (AD = 100) và RIP (AD = 120), nên tuyến đường tĩnh được ưu tiên."
    },
    {
        "id": 99,
        "question": "Các router của ABC đang chạy cả giao thức RIP và IGRP, và cùng một tuyến đường được học bằng cách định tuyến này từ cả hai phương pháp lên router. Tuy nhiên, khi bạn chạy câu lệnh \"show ip route\" bạn chỉ thấy các tuyến đường IGRP, và không phải là tuyến RIP. Tại sao có điều này",
        "options": [
            "IGRP có thời gian cập nhật nhanh hơn",
            "IGRP có AD(administrative distance) thấp hơn",
            "RIP có giá trị đo lường cao hơn các định tuyến khác",
            "Đường dẫn RIP có một vòng lặp định tuyến"
        ],
        "answer": [1],
        "explanation": "IGRP có độ ưu tiên tin cậy hơn vì chỉ số AD của IGRP là 100, nhỏ hơn AD của RIP là 120."
    },
    {
        "id": 100,
        "question": "Ở sơ đồ mạng bên dưới, HostA không thể ping HostB. Giả sử định tuyến đã được cấu hình, lý do nào dưới đây giải quyết cho vấn đề này",
        "image": "images/page_15_img_1_56.jpeg",
        "options": [
            "Interfaces Fa0/0 trên RouterB đang sử dụng một địa chỉ quảng bá.",
            "Địa chỉ của Switch A là một địa chỉ mạng con.",
            "Interfaces Serial của các router không cùng địa chỉ mạng.",
            "Interface Fa0/0 trên RouterA là một Subnet mà không được sử dụng."
        ],
        "answer": [2],
        "explanation": "Với mask /27, dải mạng của RouterA S0 là 192.168.1.32/27 (.32-.63), còn RouterB S0 là 192.168.1.64/27 (.64-.95). Hai đầu serial kết nối trực tiếp nhưng khác mạng nên không thông."
    },
    {
        "id": 101,
        "question": "Câu lệnh nào cấu hình định tuyến mặc định cho router?",
        "options": [
            "Router(config)#ip route 0.0.0.0 10.1.1.0 10.1.1.1",
            "Router(config)#ip default-route 10.1.1.0",
            "Router(config)#ip default-gateway 10.1.1.0",
            "Router(config)#ip route 0.0.0.0 0.0.0.0 10.1.1.1"
        ],
        "answer": [3],
        "explanation": "Cú pháp định tuyến mặc định (Default Route) là: `ip route 0.0.0.0 0.0.0.0 <next-hop-ip>`."
    },
    {
        "id": 102,
        "question": "Người sử dụng trên các bộ định tuyến Sài Gòn không thể có được quyền truy cập vào các máy chủ mạng nội bộ trên(Intranet Server) giao diện e0 của router Hà Nội. Sau khi kiểm tra, bạn phát hiện ra rằng các bảng định tuyến của router Sài Gòn có mất một mục nhập cho mạng e0 Hà Nội. Dòng lệnh nào dưới đây sẽ cấu hình đúng router Saigon để cho phép người sử dụng truy cập vào mạng máy chủ mạng nội bộ",
        "image": "images/page_16_img_1_59.jpeg",
        "options": [
            "Saigon(config)#ip host Hanoi 201.73.127.2",
            "Saigon(config)# ip network 202.18.18.0 255.255.255.0",
            "Saigon(config)#ip host Hanoi 201.73.127.2 255.255.255.0",
            "Saigon(config)#ip route 202.18.18.0 255.255.255.0 201.73.127.2"
        ],
        "answer": [3],
        "explanation": "Cú pháp: `ip route <mạng đích> <subnet mask> <next-hop>` -> `ip route 202.18.18.0 255.255.255.0 201.73.127.2`."
    },
    {
        "id": 103,
        "question": "Bảng thông tin tuyến đường EIGRP được tổ chức trong bộ nhớ RAM và duy trì thông qua việc sử dụng các chào hỏi (hello) và cập nhật (update) các gói tin gì?",
        "options": [
            "Neighbor table",
            "SPF table",
            "RTP table",
            "Query table"
        ],
        "answer": [0],
        "explanation": "EIGRP duy trì Neighbor table để lưu thông tin các láng giềng kề kết nối trực tiếp qua gói Hello."
    },
    {
        "id": 104,
        "question": "Bảng thông tin tuyến đường EIGRP được tổ chức trong bộ nhớ RAM và duy trì thông qua việc sử dụng các chào hỏi (hello) và cập nhật (update) các gói tin gì?",
        "options": [
            "SPF table",
            "RTP table",
            "Query table",
            "Topology table"
        ],
        "answer": [3],
        "explanation": "Topology table chứa tất cả các đường đi được học từ các láng giềng (Successor và Feasible Successor)."
    },
    {
        "id": 105,
        "question": "Câu lệnh nào cho phép xem bảng định tuyến",
        "options": [
            "show route",
            "show ip route",
            "show ip table route",
            "show ipx router"
        ],
        "answer": [1],
        "explanation": "Lệnh `show ip route` hiển thị toàn bộ bảng định tuyến IP trên Cisco Router."
    },
    {
        "id": 106,
        "question": "Lệnh nào cho phép hiển thị các lệnh khả dụng ở chế độ đó?",
        "options": [
            "help all",
            "help",
            "Tất cả các lệnh đưa ra",
            "?"
        ],
        "answer": [3],
        "explanation": "Dấu chấm hỏi `?` trong Cisco IOS cung cấp ngữ cảnh trợ giúp và danh sách lệnh khả dụng."
    },
    {
        "id": 107,
        "question": "Tổ hợp phím nào cho phép thoát khỏi setup mode?",
        "options": [
            "Ctrl K",
            "Ctrl C",
            "Ctrl Enter",
            "Ctrl End"
        ],
        "answer": [1],
        "explanation": "Bấm tổ hợp phím Ctrl + C để thoát nhanh khỏi chế độ cài đặt setup mode."
    },
    {
        "id": 108,
        "question": "Câu lệnh nào cho phép cấu hình cổng truy cập từ xa?",
        "options": [
            "Router(config)#line vty 0 4",
            "Router#line vty 0 4",
            "Router#line vty",
            "Router(config)#line vty"
        ],
        "answer": [0],
        "explanation": "Cấu hình cổng vty từ xa thực hiện ở chế độ cấu hình toàn cục: `Router(config)#line vty 0 4`."
    },
    {
        "id": 109,
        "question": "Câu lệnh nào cho phép khởi động lại router?",
        "options": [
            "Router(config)#reload",
            "Router#reload",
            "Router#reset",
            "Router>reload"
        ],
        "answer": [1],
        "explanation": "Lệnh `reload` được thực hiện ở chế độ Privileged EXEC mode (`Router#`)."
    },
    {
        "id": 110,
        "question": "Câu lệnh nào cho phép cấu hình \"khoacntt\" là mật khẩu mã hóa",
        "options": [
            "Router(config)#enable secret password khoacntt",
            "Router(config)#secret password khoacntt",
            "Router(config)#enable secret khoacntt",
            "Router(config)#enable password khoacntt"
        ],
        "answer": [2],
        "explanation": "Cú pháp đặt mật khẩu đặc quyền có mã hóa (MD5/SHA) là: `enable secret <password>`."
    },
    {
        "id": 111,
        "question": "Câu lệnh nào cho phép khai báo định tuyến tĩnh đến mạng 172.16.10.0/24 trên router?",
        "options": [
            "Router#ip route 172.16.10.0 255.255.255.0 10.1.0.2",
            "Router(config)#ip static route 172.16.10.0 255.255.255.0 10.1.0.2",
            "Router(config)#ip route 172.16.10.0 10.1.0.2",
            "Router(config)#ip route 172.16.10.0 255.255.255.0 10.1.0.2"
        ],
        "answer": [3],
        "explanation": "Cú pháp chính xác trong global config: `Router(config)#ip route 172.16.10.0 255.255.255.0 10.1.0.2`."
    },
    {
        "id": 112,
        "question": "Câu lệnh nào cho phép lưu thông tin cấu hình router",
        "options": [
            "copy running-config startup-config",
            "copy startup-config running-config",
            "copy active backup",
            "copy start run"
        ],
        "answer": [0],
        "explanation": "Để lưu cấu hình đang chạy vào NVRAM: `copy running-config startup-config` (hoặc `write memory`)."
    },
    {
        "id": 113,
        "question": "Câu lệnh nào cho phép gán địa chỉ IP 172.16.100.5 với subnet mask /24",
        "options": [
            "Router(config-if)#ip address 172.16.100.5 255.255.255.0",
            "Router(config-if)#ip address 172.16.100.5 /24",
            "Router(config)#ip address 172.16.100.5 255.255.255.0",
            "Router(config)#ip address 172.16.100.5 /24"
        ],
        "answer": [0],
        "explanation": "Thực hiện ở chế độ cấu hình giao diện `interface`: `Router(config-if)#ip address 172.16.100.5 255.255.255.0`."
    },
    {
        "id": 114,
        "question": "Câu lệnh nào cho phép xem thông tin về phần cứng của router",
        "options": [
            "show all",
            "show platform",
            "display hardware",
            "show version"
        ],
        "answer": [3],
        "explanation": "Lệnh `show version` cung cấp thông tin phần cứng, bộ nhớ, phiên bản IOS, thanh ghi config-register."
    },
    {
        "id": 115,
        "question": "Khi gõ \"cl?\", cái gì sẽ hiển thị ra?",
        "options": [
            "Cú pháp của lệnh \"clear\"",
            "Cú pháp của lệnh \"clock\"",
            "Tất cả các lệnh bắt đầu với \"cl\"",
            "Tất cả các lệnh bắt đầu với \"c\""
        ],
        "answer": [2],
        "explanation": "Gõ một tiền tố kèm theo `?` (không có dấu cách) sẽ liệt kê tất cả các lệnh bắt đầu bằng tiền tố đó."
    },
    {
        "id": 116,
        "question": "Lệnh nào cho phép copy nội dung từ NVRAM sang RAM?",
        "options": [
            "copy backup-config running-config",
            "configure nvram",
            "copy startup-config running-config",
            "copy nvram ram"
        ],
        "answer": [2],
        "explanation": "Lệnh `copy startup-config running-config` sao chép cấu hình lưu trong NVRAM vào RAM đang chạy."
    },
    {
        "id": 117,
        "question": "Lệnh nào cho phép lưu nội dung từ RAM sang NVRAM",
        "options": [
            "write memory",
            "copy ram nvram",
            "write network",
            "write backup"
        ],
        "answer": [0],
        "explanation": "Lệnh `write memory` (viết tắt `wr`) ghi nội dung cấu hình từ RAM sang NVRAM."
    },
    {
        "id": 118,
        "question": "Lệnh nào cho phép xem tên file IOS",
        "options": [
            "show IOS",
            "show version",
            "show mem",
            "show nvram"
        ],
        "answer": [1],
        "explanation": "Lệnh `show version` (hoặc `show flash`) hiển thị tên file ảnh IOS (System image file)."
    },
    {
        "id": 119,
        "question": "Lệnh nào cho phép cấu hình giá trị thanh ghi?",
        "options": [
            "Router(config)#config-register 0x2102",
            "Router#config-register 0x2102",
            "Router(config-reg)#0x2102",
            "Router>config-register 0x2102"
        ],
        "answer": [0],
        "explanation": "Trong global configuration mode: `Router(config)#config-register 0x2102`."
    },
    {
        "id": 120,
        "question": "Đâu là tên của giao thức định tuyến",
        "options": [
            "RIPv2",
            "EIGRP",
            "OSPF",
            "Tất cả đều đúng"
        ],
        "answer": [3],
        "explanation": "RIPv2, EIGRP và OSPF đều là các giao thức định tuyến động nội miền (IGP)."
    },
    {
        "id": 121,
        "question": "Bạn là quản trị mạng tại trường ĐH Thành Đô. Bạn cần xử lý khắc phục lỗi hệ thống mạng của trường được mô tả như hình dưới đây.\n\nMáy tính CS1 không thể truy cập ra Internet được. Cấu hình của CS1 như sau:\nIP address: 192.168.166.42\nSubnetmask: 255.255.255.240\nDefault gateway: 192.168.166.32\nHỏi đâu là nguyên nhân của vấn đề trên",
        "image": "images/page_19_img_1_66.jpeg",
        "options": [
            "Default gateway trùng với Broadcast ID",
            "Default gateway của máy tính không trùng với địa chỉ cổng E0 của router",
            "Địa chỉ IP của máy tính thuộc về một mạng khác với cổng E0 của router",
            "Subnet mask của máy tính không tương thích với địa chỉ IP"
        ],
        "answer": [1],
        "explanation": "Cổng router là 192.168.166.33 nhưng default gateway trên CS1 lại đặt là 192.168.166.32 (địa chỉ mạng). Vì thế gateway không trùng với địa chỉ cổng E0 của router."
    },
    {
        "id": 122,
        "question": "Bạn là quản trị mạng tại trường ĐH Thành Đô. Hệ thống mạng của trường sử dụng địa chỉ mạng 192.1.1.0 /24 và giao thức RIP. Một phần của hệ thống được mô phỏng như hình dưới.\n\nBạn muốn cấu hình router TD1 để kết nối 2 mạng LAN của 2 router. Bạn cần thực hiện những lệnh gì? (Chọn 3)",
        "image": "images/page_19_img_2_67.jpeg",
        "options": [
            "TD1(config)#interface ethernet0\n TD1(config-if)#ip address 192.1.1.129 255.255.255.192\n TD1(config-if)#no shutdown",
            "TD1(config)#interface ethernet0\n TD1(config-if)#ip address 192.1.1.97 255.255.255.192\n TD1(config-if)#no shutdown",
            "TD1(config)#interface serial0\n TD1(config-if)#ip address 192.1.1.4 255.255.255.252\n TD1(config-if)#clock rate 64000",
            "TD1(config)#interface serial0\n TD1(config-if)#ip address 192.1.1.6 255.255.255.252\n TD1(config-if)#no shutdown",
            "TD1(config)#router rip\n TD1(config-router)#network 192.1.1.4\n TD1(config-router)#network 192.1.1.128",
            "TD1(config)#router rip version 2\n TD1(config-router)#network 192.1.1.0"
        ],
        "answer": [0, 3, 5],
        "explanation": "Cấu hình TD1: (1) Cổng E0 đặt IP 192.1.1.129/26 và no shut; (2) Cổng Serial0 đặt IP 192.1.1.6/30 và no shut; (3) Định tuyến RIPv2 khai báo classful network 192.1.1.0."
    },
    {
        "id": 123,
        "question": "Bạn là quản trị mạng tại trường ĐH Thành Đô. Hệ thống mạng của trường sử dụng địa chỉ mạng 192.1.1.0 /24 và giao thức RIP. Một phần của hệ thống được mô phỏng như hình dưới.\n\nBạn muốn cấu hình router TD2 để kết nối 2 mạng LAN của 2 router. Bạn cần thực hiện lệnh gì?",
        "image": "images/page_20_img_1_70.jpeg",
        "options": [
            "TD2(config)#router rip\n TD2(config-router)#network 192.1.1.65\n TD2(config-router)#network 192.1.1.5",
            "TD2(config)#router rip\n TD2(config-router)#network 192.1.1.129\n TD2(config-router)#network 192.1.1.5",
            "TD2(config)#router rip\n TD2(config-router)#network 192.1.1.4\n TD2(config-router)#network 192.1.1.128",
            "TD2(config)#router rip\n TD2(config-router)#network 192.1.1.4\n TD2(config-router)#network 192.1.1.64"
        ],
        "answer": [3],
        "explanation": "Router TD2 kết nối trực tiếp với 2 mạng con: mạng WAN Serial 192.1.1.4 và mạng LAN E0 192.1.1.64."
    },
    {
        "id": 124,
        "question": "Bạn là quản trị mạng tại trường ĐH Thành Đô. Hệ thống mạng của trường sử dụng địa chỉ mạng 192.1.1.0 /24 và định tuyến tĩnh. Một phần của hệ thống được mô phỏng như hình dưới.\n\nBạn muốn cấu hình router TD1 để kết nối 2 mạng LAN của 2 router. Bạn cần thực hiện lệnh gì?",
        "image": "images/page_20_img_1_70.jpeg",
        "options": [
            "TD1(config)#ip route 192.1.1.129 255.255.255.192 serial0",
            "TD1(config)#ip route 192.1.1.65 255.255.255.192 serial0",
            "TD1(config)#ip route 192.1.1.64 255.255.255.192 serial0",
            "TD1(config)#ip route 192.1.1.0 255.255.255.192 serial0"
        ],
        "answer": [2],
        "explanation": "TD1 cần chỉ đường đến mạng LAN của TD2 là mạng 192.1.1.64 với subnet mask 255.255.255.192 thông qua cổng ra serial0."
    },
    {
        "id": 125,
        "question": "Bạn là quản trị mạng tại trường ĐH Thành Đô. Hệ thống mạng của trường sử dụng địa chỉ mạng 192.1.1.0 /24 và định tuyến tĩnh. Một phần của hệ thống được mô phỏng như hình dưới.\n\nBạn muốn cấu hình router TD2 để kết nối 2 mạng LAN của 2 router. Bạn cần thực hiện lệnh gì?",
        "image": "images/page_21_img_1_74.jpeg",
        "options": [
            "TD2(config)#ip route 192.1.1.129 255.255.255.192 serial0",
            "TD2(config)#ip route 192.1.1.65 255.255.255.192 serial0",
            "TD2(config)#ip route 192.1.1.128 255.255.255.192 serial0",
            "TD2(config)#ip route 192.1.1.0 255.255.255.192 serial0"
        ],
        "answer": [2],
        "explanation": "TD2 cần chỉ đường đến mạng LAN của TD1 là mạng 192.1.1.128 với subnet mask 255.255.255.192 thông qua cổng ra serial0."
    },
    {
        "id": 126,
        "question": "Bạn là quản trị mạng tại trường ĐH Thành Đô. Hệ thống mạng của trường sử dụng địa chỉ mạng 192.1.1.0 /24 và giao thức EIGRP. Một phần của hệ thống được mô phỏng như hình dưới.\n\nBạn muốn cấu hình router TD1 để kết nối 2 mạng LAN của 2 router. Bạn cần thực hiện lệnh gì?",
        "image": "images/page_21_img_2_73.jpeg",
        "options": [
            "TD1(config)#router eigrp 100\n TD1(config-router)#network 192.1.1.65 255.255.255.192\n TD1(config-router)#network 192.1.1.5 255.255.255.252",
            "TD1(config)#router eigrp 100\n TD1(config-router)#network 192.1.1.129 255.255.255.192\n TD1(config-router)#network 192.1.1.5 255.255.255.252",
            "TD1(config)#router eigrp 100\n TD1(config-router)#network 192.1.1.4 255.255.255.252\n TD1(config-router)#network 192.1.1.128 255.255.255.192",
            "TD1(config)#router eigrp 100\n TD1(config-router)#network 192.1.1.4 255.255.255.252\n TD1(config-router)#network 192.1.1.64 255.255.255.192"
        ],
        "answer": [2],
        "explanation": "TD1 quảng bá 2 mạng trực tiếp kết nối với nó: mạng serial 192.1.1.4 255.255.255.252 và mạng LAN 192.1.1.128 255.255.255.192."
    },
    {
        "id": 127,
        "question": "Bạn là quản trị mạng tại trường ĐH Thành Đô. Hệ thống mạng của trường sử dụng địa chỉ mạng 192.1.1.0 /24 và giao thức EIGRP. Một phần của hệ thống được mô phỏng như hình dưới.\n\nBạn muốn cấu hình router TD2 để kết nối 2 mạng LAN của 2 router. Bạn cần thực hiện lệnh gì?",
        "image": "images/page_22_img_1_77.jpeg",
        "options": [
            "TD2(config)#router eigrp 100\n TD2(config-router)#network 192.1.1.65 255.255.255.192\n TD2(config-router)#network 192.1.1.5 255.255.255.252",
            "TD2(config)#router eigrp 100\n TD2(config-router)#network 192.1.1.129 255.255.255.192\n TD2(config-router)#network 192.1.1.5 255.255.255.252",
            "TD2(config)#router eigrp 100\n TD2(config-router)#network 192.1.1.4 255.255.255.252\n TD2(config-router)#network 192.1.1.128 255.255.255.192",
            "TD2(config)#router eigrp 100\n TD2(config-router)#network 192.1.1.4 255.255.255.252\n TD2(config-router)#network 192.1.1.64 255.255.255.192"
        ],
        "answer": [3],
        "explanation": "TD2 quảng bá 2 mạng trực tiếp kết nối với nó: mạng serial 192.1.1.4 255.255.255.252 và mạng LAN 192.1.1.64 255.255.255.192."
    },
    {
        "id": 128,
        "question": "Bạn là quản trị mạng tại trường ĐH Thành Đô. Hệ thống mạng của trường sử dụng địa chỉ mạng 192.1.1.0 /24. Bạn muốn cấu hình giao thức OSPF area 0 trên router. Bạn sẽ sử dụng những lệnh nào trong số các lệnh sau? CHỌN 2",
        "options": [
            "Router(config-router)#network 192.1.1.0 0.0.0.255 0",
            "Router(config-router)#network 192.1.1.0 0.0.0.255 area 0",
            "Router(config-router)#network 192.1.1.0 255.255.255.0 area 0",
            "Router(config)#router ospf 0",
            "Router(config)#router ospf 1",
            "Router(config)#router ospf area 0"
        ],
        "answer": [1, 4],
        "explanation": "Kích hoạt tiến trình OSPF: `router ospf 1` (Process ID từ 1-65535, không được dùng 0); lệnh quảng bá dùng wildcard mask: `network 192.1.1.0 0.0.0.255 area 0`."
    },
    {
        "id": 129,
        "question": "Câu nào sau đây mô tả về định tuyến động",
        "options": [
            "Yêu cầu các tuyến đường được cấu hình bằng tay",
            "Tự động điều chỉnh khi mạng thay đổi",
            "Được sử dụng khi chỉ có một đường dẫn đến đích",
            "Người quản trị tốn nhiều thời gian hơn khi sử dụng phương pháp định tuyến động"
        ],
        "answer": [1],
        "explanation": "Định tuyến động tự động học bảng định tuyến và thích ứng, tự tính toán lại đường đi khi topo mạng thay đổi."
    },
    {
        "id": 130,
        "question": "Giao thức nào KHÔNG hoạt động theo kỹ thuật định tuyến Distance Vector?",
        "options": [
            "RIP",
            "IGRP",
            "OSPF",
            "RIPv2"
        ],
        "answer": [2],
        "explanation": "OSPF hoạt động theo kỹ thuật Link-State (trạng thái liên kết), không phải Distance Vector."
    },
    {
        "id": 131,
        "question": "Giao thức định tuyến nào hoạt động theo kỹ thuật định tuyến Link state?",
        "options": [
            "RIP",
            "IGRP",
            "OSPF",
            "RIPv2"
        ],
        "answer": [2],
        "explanation": "OSPF (Open Shortest Path First) là giao thức định tuyến Link-State điển hình."
    },
    {
        "id": 132,
        "question": "Giao thức định tuyến nào lấy hop – count làm tiêu chí tính trọng số tuyến đường",
        "options": [
            "RIP",
            "IGRP",
            "EIGRP",
            "OSPF"
        ],
        "answer": [0],
        "explanation": "RIP (Routing Information Protocol) sử dụng số bước nhảy (hop count) làm metric duy nhất (tối đa 15 hop)."
    },
    {
        "id": 133,
        "question": "Gói tin hello được gửi theo định kì mặc định bao nhiêu giây trên một lần ?",
        "options": [
            "8s/lần",
            "9s/lần",
            "10s/lần",
            "11s/lần"
        ],
        "answer": [2],
        "explanation": "Thời gian gửi gói tin Hello mặc định trong OSPF trên mạng Broadcast / Point-to-Point là 10 giây/lần."
    },
    {
        "id": 134,
        "question": "Câu lệnh nào dưới đây để xóa và khởi động lại OSPF",
        "options": [
            "clear ip ospf process",
            "clear ip ospf",
            "clear ospf",
            "delete ospf"
        ],
        "answer": [0],
        "explanation": "Lệnh `clear ip ospf process` khởi động lại tiến trình OSPF mà không cần reboot router."
    },
    {
        "id": 135,
        "question": "Khi thiết lập lại giá trị Router – ID cho Router có cần phải khởi động lại Router hay cấu hình lại OSPF hay không ?",
        "options": [
            "Có",
            "Không",
            "Tùy trường hợp"
        ],
        "answer": [0],
        "explanation": "Để Router ID mới có hiệu lực, cần reload router hoặc khởi động lại tiến trình OSPF bằng lệnh `clear ip ospf process`."
    },
    {
        "id": 136,
        "question": "Hello timer là gì ?",
        "options": [
            "Khoảng thời gian gửi gói tin hello ra khỏi một cổng chạy OSPF",
            "Khoảng thời gian định kỳ gửi gói tin hello ra khỏi một cổng chạy OSPF",
            "Khoảng thời gian để gửi gói tin hello",
            "Tất cả đều sai"
        ],
        "answer": [1],
        "explanation": "Hello timer là khoảng thời gian định kỳ giữa các lần gửi gói tin Hello ra khỏi interface chạy OSPF để duy trì quan hệ láng giềng."
    },
    {
        "id": 137,
        "question": "Trong OSPF khi dùng giải thuật SPF để tính toán đường đi thì đường truyền tốc độ và chi phí OSPF sẽ như thế nào ?",
        "options": [
            "Tốc độ càng thấp, chi phí OSPF tương ứng thấp",
            "Tốc độ càng cao, chi phí OSPF tương ứng cao",
            "Tốc độ càng cao, chi phí OSPF tương ứng thấp",
            "Tốc độ càng thấp, chi phí OSPF tương ứng cao"
        ],
        "answer": [2],
        "explanation": "Công thức chi phí (Cost) của OSPF = Reference Bandwidth / Interface Bandwidth. Do đó đường truyền có tốc độ (băng thông) càng cao thì Cost càng thấp."
    },
    {
        "id": 138,
        "question": "Giao thức nào dưới đây hoạt động theo cả Distance vector và Link state?",
        "options": [
            "EIGRP",
            "IGRP",
            "RIP",
            "OSPF"
        ],
        "answer": [0],
        "explanation": "EIGRP là giao thức định tuyến lai (Advanced Distance Vector / Hybrid) kết hợp ưu điểm của Distance Vector và Link-State."
    },
    {
        "id": 139,
        "question": "Hello timer định kỳ mặc định của EIGRP là bao nhiêu giây?",
        "options": [
            "5s",
            "8s",
            "10s",
            "16s"
        ],
        "answer": [0],
        "explanation": "Trên các đường truyền tốc độ cao (Broadcast Ethernet, Point-to-point), Hello timer mặc định của EIGRP là 5 giây."
    },
    {
        "id": 140,
        "question": "Số AD được sử dụng để làm gì?",
        "options": [
            "Để xác định trọng số của tuyến đường",
            "Để biết router có bao nhiêu cổng Serial",
            "Để đánh giá mức độ tin cậy của giao thức định tuyến",
            "Để đánh giá độ trễ của đường truyền"
        ],
        "answer": [2],
        "explanation": "Administrative Distance (AD) thể hiện mức độ tin cậy của nguồn thông tin định tuyến. Giá trị AD càng nhỏ thì càng tin cậy."
    },
    {
        "id": 141,
        "question": "Metric của tuyến đường được đánh giá dựa trên tiêu chí nào",
        "options": [
            "Dựa trên hop-count của tuyến đường. Càng ít càng tốt",
            "Dựa trên độ trễ của tuyến đường",
            "Dựa trên băng thông của tuyến đường",
            "Tùy thuộc vào giao thức định tuyến"
        ],
        "answer": [3],
        "explanation": "Mỗi giao thức định tuyến dùng tiêu chí metric khác nhau: RIP dùng hop count, OSPF dùng chi phí băng thông, EIGRP dùng kết hợp băng thông và độ trễ."
    },
    {
        "id": 142,
        "question": "Khi một hệ thống mạng được cấu hình định tuyến bằng cả 2 phương thức: Dùng định tuyến tĩnh và giao thức RIP. Router sẽ lựa chọn tuyến đường theo phương thức nào?",
        "options": [
            "Định tuyến tĩnh",
            "Giao thức RIP",
            "Không chọn tuyến đường nào",
            "Chọn cả 2. Sử dụng luân phiên"
        ],
        "answer": [0],
        "explanation": "Định tuyến tĩnh có AD = 1, trong khi RIP có AD = 120. Router luôn chọn tuyến đường có AD thấp hơn là định tuyến tĩnh."
    },
    {
        "id": 143,
        "question": "Khi một hệ thống mạng được cấu hình định tuyến bằng cả 2 phương thức: Dùng định tuyến tĩnh và giao thức EIGRP. Router sẽ lựa chọn tuyến đường theo phương thức nào?",
        "options": [
            "Định tuyến tĩnh",
            "Giao thức EIGRP",
            "Không chọn tuyến đường nào",
            "Chọn cả 2. Sử dụng luân phiên"
        ],
        "answer": [0],
        "explanation": "Định tuyến tĩnh có AD = 1, EIGRP nội miền có AD = 90. Tuyến đường tĩnh có AD nhỏ hơn nên được chọn."
    },
    {
        "id": 144,
        "question": "Khi một hệ thống mạng được cấu hình định tuyến bằng cả 2 phương thức: Dùng EIGRP và giao thức RIP. Router sẽ lựa chọn tuyến đường theo phương thức nào?",
        "options": [
            "Giao thức EIGRP",
            "Giao thức RIP",
            "Không chọn tuyến đường nào",
            "Chọn cả 2. Sử dụng luân phiên"
        ],
        "answer": [0],
        "explanation": "EIGRP có AD = 90, nhỏ hơn AD của RIP là 120, nên router chọn tuyến EIGRP."
    },
    {
        "id": 145,
        "question": "Câu lệnh nào nằm trong số các câu lệnh phải dùng khi thiết lập telnet",
        "options": [
            "Router(config)#enable password thanhdo",
            "Router(config)#config-register 0x2102",
            "Router(config)#line console 0",
            "Router(config)#confreg 0x2102"
        ],
        "answer": [0],
        "explanation": "Để telnet vào router Cisco thành công, bắt buộc phải đặt enable password/secret để cho phép người dùng vào chế độ đặc quyền."
    },
    {
        "id": 146,
        "question": "Câu lệnh nào nằm trong số các câu lệnh phải dùng khi thiết lập telnet",
        "options": [
            "Router(config)#line vty 0 4",
            "Router(config)#config-register 0x2102",
            "Router(config)#line console 0",
            "Router(config)#logging synchronous"
        ],
        "answer": [0],
        "explanation": "Cần cấu hình các đường ảo vty: `line vty 0 4` để thiết lập mật khẩu truy cập telnet."
    },
    {
        "id": 147,
        "question": "Câu lệnh nào nằm trong số các câu lệnh phải dùng khi thiết lập telnet",
        "options": [
            "Router(config)#transport input telnet",
            "Router(config)#input transport vty",
            "Router(config)#line console 0",
            "Router(config)#logging synchronous"
        ],
        "answer": [0],
        "explanation": "Lệnh `transport input telnet` (cấu hình trong line vty) quy định cho phép giao thức telnet kết nối vào thiết bị."
    },
    {
        "id": 148,
        "question": "Định tuyến tĩnh là loại định tuyến",
        "options": [
            "Dùng cho mạng lớn cấu trúc phức tạp",
            "Nhà quản trị chỉ việc cấu hình giao thức định tuyến cho Router",
            "Nhà quản trị phải cấu hình từng dòng lệnh cho các mạng đích cần thiết",
            "Router có thể thay đổi tuyến đường trong trường hợp cấu trúc mạng thay đổi"
        ],
        "answer": [2],
        "explanation": "Định tuyến tĩnh đòi hỏi quản trị viên phải cấu hình thủ công từng route đến từng mạng đích trên router."
    },
    {
        "id": 149,
        "question": "Số AD của giao thức RIP là bao nhiêu?",
        "options": [
            "1",
            "90",
            "110",
            "120"
        ],
        "answer": [3],
        "explanation": "Administrative Distance mặc định của giao thức RIP là 120."
    },
    {
        "id": 150,
        "question": "Số AD của định tuyến tĩnh là bao nhiêu?",
        "options": [
            "1",
            "90",
            "110",
            "120"
        ],
        "answer": [0],
        "explanation": "Administrative Distance mặc định của Static Route trỏ next-hop IP là 1."
    },
    {
        "id": 151,
        "question": "Số AD của giao thức OSPF là bao nhiêu?",
        "options": [
            "1",
            "90",
            "110",
            "120"
        ],
        "answer": [2],
        "explanation": "Administrative Distance mặc định của OSPF trên thiết bị Cisco là 110."
    },
    {
        "id": 152,
        "question": "Số AD của giao thức EIGRP là bao nhiêu?",
        "options": [
            "1",
            "90",
            "110",
            "120"
        ],
        "answer": [1],
        "explanation": "Administrative Distance mặc định của tuyến đường nội miền (Internal) EIGRP là 90."
    },
    {
        "id": 153,
        "question": "Phát biểu nào đúng khi nói về kỹ thuật Distance Vector?",
        "options": [
            "Sử dụng hop count để tính metric",
            "Chỉ gửi update khi có sự thay đổi về mô hình mạng",
            "Gửi bảng định tuyến đến router neighbors",
            "Tất cả đều đúng"
        ],
        "answer": [2],
        "explanation": "Đặc trưng cốt lõi của giải thuật Distance Vector (Routing by rumor) là gửi định kỳ toàn bộ bảng định tuyến tới các router láng giềng kề cận."
    },
    {
        "id": 154,
        "question": "Lợi thế lớn của Frame Relay qua ISDN là gì?",
        "options": [
            "Chi phí rẻ hơn.",
            "Dễ cấu hình.",
            "Ít phí trên router.",
            "Kiểm soát hoàn toàn mọi thiết bị trong đường dẫn."
        ],
        "answer": [0],
        "explanation": "Frame Relay chia sẻ băng thông mạng công cộng, chi phí thuê kênh ảo rẻ hơn đáng kể so với ISDN hay kênh thuê riêng."
    },
    {
        "id": 155,
        "question": "Thiết bị nào thường tạo nên một đám mây Frame Relay?",
        "options": [
            "Frame Relay switch (DCEs)",
            "Frame Relay switch (DTEs)",
            "Frame Relay router (DCEs)",
            "Frame Relay router (DTEs)"
        ],
        "answer": [0],
        "explanation": "Mạng đám mây Frame Relay của nhà cung cấp dịch vụ được tạo bởi các Frame Relay switch đóng vai trò thiết bị DCE (Data Circuit-terminating Equipment)."
    },
    {
        "id": 156,
        "question": "Điền từ còn thiếu vào dấm ba chấm: \".....là một mạch ảo mạng diện rộng đã được thiết kế để đáp ứng nhu cầu cho một loại mới của WAN cuối những năm 1980 và đầu những năm 1990.\"",
        "options": [
            "X.25",
            "Frame Relay",
            "ATM",
            "Không có phương án nào đúng"
        ],
        "answer": [1],
        "explanation": "Frame Relay là công nghệ chuyển mạch gói mạch ảo WAN ra đời cuối thập niên 80 - đầu thập niên 90 để thay thế X.25."
    },
    {
        "id": 157,
        "question": "Điền từ còn thiếu vào ô trống: \"Frame Relay cung cấp .....\"",
        "options": [
            "PVC",
            "SVCs",
            "Cả PVC và SVCs",
            "Tất cả đều sai"
        ],
        "answer": [2],
        "explanation": "Frame Relay hỗ trợ cả hai loại mạch ảo: PVC (Permanent Virtual Circuit) và SVC (Switched Virtual Circuit)."
    },
    {
        "id": 158,
        "question": "Điền từ còn thiếu vào ô trống: \"Frame Relay có _______.\"",
        "options": [
            "Chỉ có lớp vật lý",
            "Chỉ có các liên kết dữ liệu",
            "Các lớp vật lý và liên kết dữ liệu",
            "Lớp vật lý, và các lớp mạng"
        ],
        "answer": [2],
        "explanation": "Frame Relay là giao thức hoạt động tại Tầng 1 (Physical) và Tầng 2 (Data Link) của mô hình OSI."
    },
    {
        "id": 159,
        "question": "Cho mô hình mạng dưới đây. Dịch vụ nào được sử dụng để cho phép Internet kết nối được đến các máy tính trong mạng",
        "image": "images/page_27_img_1_94.jpeg",
        "options": [
            "Address translation",
            "DHCP services",
            "FTPD",
            "Web services"
        ],
        "answer": [0],
        "explanation": "NAT (Network Address Translation) biên dịch địa chỉ IP riêng của các máy tính trong LAN thành địa chỉ IP công cộng ra ngoài Internet."
    },
    {
        "id": 160,
        "question": "Virtual LAN (VLAN) là một nhóm các thiết bị kết nối mạng trong các cùng ......",
        "options": [
            "Hệ thống tự trị.",
            "Miền quảng bá",
            "Miền băng thông",
            "Miền xung đột"
        ],
        "answer": [1],
        "explanation": "VLAN (Mạng LAN ảo) gom nhóm các cổng và thiết bị vào trong cùng một miền quảng bá (Broadcast Domain) logic."
    },
    {
        "id": 161,
        "question": "Công ty ABC đã thuê bạn như một nhà tư vấn để thêm một VLAN mới đặt tên là SALES trong Switch. Các cấu hình sau đây là đúng sự thật liên quan đến các VLAN này?",
        "options": [
            "Các VLAN phải được tạo ra",
            "Một địa chỉ IP phải được cấu hình cho các SALES VLAN",
            "Các VLAN phải được thêm vào miền STP"
        ],
        "answer": [0],
        "explanation": "Trước khi sử dụng hoặc gán cổng, VLAN phải được tạo ra trên Switch (ví dụ: `vlan 10`)."
    },
    {
        "id": 162,
        "question": "Công ty ABC đã thuê bạn như một nhà tư vấn để thêm một VLAN mới đặt tên là SALES trong Switch. Các cấu hình sau đây là đúng sự thật liên quan đến các VLAN này?",
        "options": [
            "Các VLAN phải được đặt tên",
            "Một địa chỉ IP phải được cấu hình cho các SALES VLAN",
            "Các VLAN phải được thêm vào miền STP"
        ],
        "answer": [0],
        "explanation": "Theo yêu cầu đặt tên là SALES, VLAN phải được cấu hình lệnh gán tên (`name SALES`)."
    },
    {
        "id": 163,
        "question": "Công ty ABC đã thuê bạn như một nhà tư vấn để thêm một VLAN mới đặt tên là SALES trong Switch. Các cấu hình sau đây là đúng sự thật liên quan đến các VLAN này?",
        "options": [
            "Một địa chỉ IP phải được cấu hình cho các SALES VLAN",
            "Các cổng mong muốn phải được bổ sung vào các VLAN mới",
            "Các VLAN phải được thêm vào miền STP"
        ],
        "answer": [1],
        "explanation": "Sau khi tạo VLAN, các cổng giao tiếp tương ứng phải được gán vào VLAN đó (`switchport access vlan <id>`)."
    },
    {
        "id": 164,
        "question": "Khi một packet đi từ host này đến host kia, một gói tin (packet) có thể gặp các vấn đề:",
        "options": [
            "Delay",
            "Jitter",
            "Loss",
            "Tất cả các tùy chọn đều đúng"
        ],
        "answer": [3],
        "explanation": "Các vấn đề về chất lượng dịch vụ QoS của gói tin trên đường truyền gồm: Độ trễ (Delay), Độ rung trễ pha (Jitter) và Mất gói (Packet Loss)."
    },
    {
        "id": 165,
        "question": "Chuyển mạch (Switching) là gì:",
        "options": [
            "Thiết lập đường đi tối ưu cho gói tin",
            "Chạy các giao thức định tuyến để xác định đường đi tối ưu nhất đến một đích đến nào đó",
            "Di chuyển một gói tin từ interface này qua interface kia của thiết bị.",
            "Tất cả đều sai"
        ],
        "answer": [2],
        "explanation": "Chuyển mạch (Switching) là hành động nhận gói tin từ cổng này và chuyển tiếp tức thì sang cổng khác trên cùng thiết bị."
    },
    {
        "id": 166,
        "question": "VLAN là viết tắt của từ gì?",
        "options": [
            "Virtual LAN",
            "Visual LAN",
            "Vision LAN"
        ],
        "answer": [0],
        "explanation": "VLAN viết tắt của Virtual Local Area Network (Mạng cục bộ ảo)."
    },
    {
        "id": 167,
        "question": "Đâu không phải là 1 loại VLAN?",
        "options": [
            "Port Based VLAN",
            "MAC Address Based VLAN",
            "Protocol Based VLAN",
            "IP Based VLAN"
        ],
        "answer": [3],
        "explanation": "Các phân loại VLAN tiêu chuẩn gồm có Port-based, MAC-based, Protocol-based. IP Based VLAN không phải phân loại chuẩn thông thường."
    },
    {
        "id": 168,
        "question": "Câu lệnh nào dùng để truy cập vào chế độ cấu hình VLAN?",
        "options": [
            "Switch(config)#vlan vlan_number",
            "Switch(config)#virtual lan",
            "Switch#vlan vlan_number",
            "Switch#virtual lan"
        ],
        "answer": [0],
        "explanation": "Cú pháp: `Switch(config)#vlan <vlan_id>` để vào cấu hình VLAN."
    },
    {
        "id": 169,
        "question": "Câu lệnh nào dùng để đặt tên cho VLAN?",
        "options": [
            "Switch(config)#vlan vlan_name",
            "Switch(config-vlan)#vlan vlan_name",
            "Switch(config-vlan)#name vlan_name",
            "Switch(config-vlan)#vlan name vlan_name"
        ],
        "answer": [2],
        "explanation": "Trong config-vlan mode: `Switch(config-vlan)#name <vlan_name>`."
    },
    {
        "id": 170,
        "question": "Câu lệnh nào dùng để gán cổng Fast Ethernet 1/0 vào VLAN 10",
        "options": [
            "Switch(config-vlan)#switchport Fast Ethernet 1/0 access vlan 10",
            "Switch(config-vlan)#switchport access vlan 10 Fast Ethernet 1/0",
            "Switch(config-if)#switchport access vlan 10"
        ],
        "answer": [2],
        "explanation": "Trong interface mode của cổng Fa1/0: `Switch(config-if)#switchport access vlan 10`."
    },
    {
        "id": 171,
        "question": "Câu lệnh nào dùng để gán cổng Gigabit Ethernet 0/0 vào VLAN 10",
        "options": [
            "Switch(config-vlan)#switchport Gigabit Ethernet 0/0 access vlan 10",
            "Switch(config-vlan)#switchport access vlan 10 Gigabit Ethernet 0/0",
            "Switch(config-if)#switchport access vlan 10"
        ],
        "answer": [2],
        "explanation": "Trong interface mode của cổng Gi0/0: `Switch(config-if)#switchport access vlan 10`."
    },
    {
        "id": 172,
        "question": "Câu lệnh nào được dùng trong quá trình gán các cổng Gigabit Ethernet 0/0 tới Gigabit Ethernet 0/4 vào VLAN 10",
        "options": [
            "Switch(config-vlan)#switchport Gigabit Ethernet 0/0 to 0/4 access vlan 10",
            "Switch(config-vlan)#switchport access vlan 10 Gigabit Ethernet 0/0 to 0/4",
            "Switch(config)#switchport access vlan 10",
            "Switch(config-vlan)#switchport access vlan 10 range Gigabit Ethernet 0/0 - 4"
        ],
        "answer": [2],
        "explanation": "Lệnh gán VLAN trong quá trình cấu hình cổng là `switchport access vlan 10`."
    },
    {
        "id": 173,
        "question": "Câu lệnh nào được dùng trong quá trình gán các cổng Gigabit Ethernet 0/0 tới Gigabit Ethernet 0/4 vào VLAN 10",
        "options": [
            "Switch(config-vlan)#switchport Gigabit Ethernet 0/0 to 0/4 access vlan 10",
            "Switch(config-vlan)#switchport access vlan 10 Gigabit Ethernet 0/0 to 0/4",
            "Switch(config)#interface range Gigabit Ethernet 0/0 - 4",
            "Switch(config-vlan)#switchport access vlan 10 range Gigabit Ethernet 0/0 - 4"
        ],
        "answer": [2],
        "explanation": "Để chọn đồng thời một dải cổng từ Gi0/0 đến Gi0/4, dùng lệnh `interface range Gigabit Ethernet 0/0 - 4`."
    },
    {
        "id": 174,
        "question": "Để xóa VLAN, dùng lệnh nào?",
        "options": [
            "Switch(config)#no vlan vlan_number",
            "Switch(config)#clear vlan vlan_number",
            "Switch(config-vlan)# no vlan vlan_number",
            "Switch(config-vlan)#clear vlan vlan_number"
        ],
        "answer": [0],
        "explanation": "Để xóa một VLAN trong chế độ global configuration: `Switch(config)#no vlan <vlan_number>`."
    },
    {
        "id": 175,
        "question": "Câu lệnh nào để xem thông tin VLAN có ID = 2? Chọn đáp án chính xác nhất",
        "options": [
            "Switch#show vlan 2",
            "Switch(config)#show vlan brief",
            "Switch#show vlan id 2",
            "Switch#show vlan number 2"
        ],
        "answer": [2],
        "explanation": "Cú pháp chính xác nhất để xem thông tin chi tiết một VLAN cụ thể là: `Switch#show vlan id 2`."
    },
    {
        "id": 176,
        "question": "Câu lệnh nào để xem thông tin của tất cả các VLAN?",
        "options": [
            "Switch#show vlan brief",
            "Switch#show vlan info",
            "Switch#show vlan name",
            "Switch#show vlan default"
        ],
        "answer": [0],
        "explanation": "Lệnh `Switch#show vlan brief` hiển thị bảng tóm tắt danh sách tất cả các VLAN và cổng tương ứng."
    }
]

print(f"Total questions compiled: {len(questions)}")

# Write to questions.js
js_content = "// Ngân hàng câu hỏi trắc nghiệm Quản trị mạng (176 câu)\n"
js_content += "// Đáp án đã được đối chiếu chuẩn xác theo các phương án bôi vàng trong tài liệu gốc\n"
js_content += "const QUIZ_DATABASE = " + json.dumps(questions, ensure_ascii=False, indent=2) + ";\n"

with open(r"C:\Users\ADMIN\.gemini\antigravity-ide\scratch\trac-nghiem-quan-tri-mang\questions.js", "w", encoding="utf-8") as f:
    f.write(js_content)

print("Saved to questions.js successfully with all original image paths!")
