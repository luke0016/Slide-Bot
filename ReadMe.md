# Sunum Hazırlama – Local LLM ile Sunum Taslağı Üretimi

Bu program, uzun metinleri (PDF, DOCX veya terminalden girilen metin) local LLM (Gemma 3:4b) kullanarak 
PowerPoint sunum formatında başlık ve kısa maddeler halinde özetleyen bir terminal uygulamasıdır.

Bu proje yalnızca sunum taslağı üretir, doğrudan PPTX dosyası oluşturmaz. Üretilen çıktı, slayt slayt
düzenlenmiş metin şeklinde terminalde gösterilir.

---

## Nasıl Çalışır?

Uygulama çalıştırıldığında verilen girdiye göre metni okur ve bu metni önceden tanımlanmış bir prompt ile
local LLM’e gönderir. LLM, her slayt için tek bir başlık ve 3–6 adet kısa madde olacak şekilde sunum formatında bir çıktı üretir.

Çalışma akışı şu şekildedir:

1. PDF, DOCX veya terminalden metin alınır  
2. Metin LLM’e gönderilir  
3. Sunum taslağı terminale yazdırılır  

---

## Gereksinimler

- Python 3.11 veya üzeri  
- Ollama  
- Ollama üzerinde kurulu gemma3:4b modeli  

Gerekli Python paketleri:
- requests  
- pdfplumber  
- python-docx  

Kütüphaneleri bu şekilde kurun:
```bash
pip install -r requirements.txt