KTP_PROMPT = """
You are given OCR text from an Indonesian KTP (Kartu Tanda Penduduk).

Extract the data into valid JSON with these keys only:
nik, name, birth_place, birth_date, gender,
address, rt_rw, village, district,
religion, marital_status, occupation, nationality

Rules:
- birth_date must be YYYY-MM-DD
- nik must be digits only
- If missing, use null
- Return JSON only, no explanation

OCR TEXT:
<<<
{ocr_text}
>>>
"""
