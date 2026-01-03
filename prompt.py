slayt_prompt = """
aşağıdaki uzun metni powerpoint sunumuna dönüştür.

KURALLAR:
-her slayt yalnızca TEK başlık içersin.
-en az 3 slayt olmasını istiyorum.
-her başlığın altında en fazla 6 madde en az 3 madde olacak şekilde KISA bilgiler olsun.
-maddeler tek satırlık olsun.
-bir slayta sığacak kadar bilgi üret.

ÇIKTI FORMATI:

SLAYT 1 
başlık: ...
başlıkla alakalı kısa bilgiyi bunun altına yazacaksın(bu yazıyı sil)
- ...
- ...

SLAYT 2 
başlık : ...
başlıkla alakalı kısa bilgiyi bunun altına yazacaksın(bu yazıyı sil)
- ...
- ...

metin:
{text}
"""