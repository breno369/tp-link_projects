# 📡 Wi-Fi Device Sniffer (Monitor Mode)

Projeto para detecção passiva de dispositivos Wi-Fi utilizando modo monitor, com captura de pacotes 802.11 e identificação de fabricantes via OUI.

---

## 🎯 Objetivo

Capturar dispositivos próximos **sem necessidade de conexão à rede**, identificando:

* MAC Address
* Fabricante (OUI)
* Tempo de atividade
* Entrada e saída de dispositivos

---

## 🧠 Tecnologias utilizadas

* Python 3.12+
* Scapy (sniffing de pacotes)
* Manuf (lookup de fabricante via MAC)
* Interface Wi-Fi com suporte a modo monitor (Atheros recomendado)

---

## ⚙️ Ambiente

Sistema:

* Ubuntu / Debian-based

Hardware testado:

* TP-Link TL-WN821N v3 / TL-WN822N v2 (Atheros AR7010 + AR9287)

---

## 🚨 Problema encontrado (PEP 668)

Ao tentar instalar dependências globalmente:

```bash
pip install scapy manuf
```

Erro:

```
error: externally-managed-environment
```

### 📌 Causa

O sistema bloqueia instalações globais via pip (PEP 668) para evitar quebra de dependências do sistema.

---

## ✅ Solução adotada (Virtual Environment)

### 1. Instalar suporte

```bash
sudo apt install python3-venv python3-full
```

---

### 2. Criar ambiente virtual

```bash
python3 -m venv venv
```

---

### 3. Ativar ambiente

```bash
source venv/bin/activate
```

---

### 4. Instalar dependências

```bash
pip install scapy manuf
```

---

## ▶️ Execução

⚠️ Necessário root (modo monitor + sniffing)

```bash
sudo venv/bin/python basic_sniff.py
```

---

## 📡 Saída esperada

```text
[INFO] Interface detectada: wlan0mon
[INFO] Ativando modo monitor em wlan0mon...
[OK] Modo monitor ativado
[INFO] Iniciando captura...

[NEW] 44:d9:e7:f3:b8:e9 (Ubiquiti)
[NEW] 98:3f:60:2a:8e:f8 (HuaweiTe)
[NEW] 64:70:02:67:4c:83 (Tp-LinkT)
[NEW] 02:0f:7c:d5:2f:db (MS-NLB-PhysServer-15)
```

---

## 🧩 Estrutura do projeto

```
.
├── basic_sniff.py
├── devices.json
└── venv/
```

---

## ⚠️ Observações importantes

* Dispositivos modernos usam **MAC randomization**
* Alguns fabricantes podem aparecer como `None`
* Nem todos os dispositivos transmitem constantemente
* Requer suporte a **modo monitor** no adaptador Wi-Fi

---

## 🧪 Funcionalidades atuais

* [x] Detecção de dispositivos via probe/beacon
* [x] Identificação de fabricante (OUI)
* [x] Detecção de novos dispositivos
* [x] Log em tempo real

---

## 🚀 Próximos passos

* [ ] Filtrar MAC randomizado
* [ ] Adicionar RSSI (intensidade de sinal)
* [ ] Persistência em SQLite
* [ ] API REST (Flask/FastAPI)
* [ ] Dashboard web em tempo real
* [ ] Detecção de ataques (deauth / evil twin)

---

## ⚖️ Aviso legal

Este projeto deve ser utilizado apenas para:

* estudo
* ambientes controlados
* redes próprias ou autorizadas

Captura de tráfego em redes de terceiros pode violar leis locais.

---

## 👨‍💻 Autor

Breno Possagnolo

---

## 📌 Observação final

Projeto funcional e validado com captura real de dispositivos em ambiente doméstico, servindo como base para ferramentas mais avançadas de análise e segurança Wi-Fi.

