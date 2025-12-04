Python 3.11.2 (tags/v3.11.2:878ead1, Feb  7 2023, 16:38:35) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 5, in <module>
    df = pd.read_excel('RestrictionEnzymes.xlsx')
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\util\_decorators.py", line 211, in wrapper
    return func(*args, **kwargs)
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\util\_decorators.py", line 331, in wrapper
    return func(*args, **kwargs)
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\io\excel\_base.py", line 482, in read_excel
    io = ExcelFile(io, storage_options=storage_options, engine=engine)
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\io\excel\_base.py", line 1652, in __init__
    ext = inspect_excel_format(
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\io\excel\_base.py", line 1525, in inspect_excel_format
    with get_handle(
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\io\common.py", line 865, in get_handle
    handle = open(handle, ioargs.mode)
FileNotFoundError: [Errno 2] No such file or directory: 'RestrictionEnzymes.xlsx'

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
['AatII' 'AbaSI' 'Acc65I' 'AccI' 'AciI' 'AclI' 'AcuI' 'AfeI' 'AflII'
 'AflIII' 'AgeI-HF®' 'AhdI' 'AleI-v2' 'AluI' 'AlwI' 'AlwNI' 'ApaI' 'ApaLI'
 'ApeKI' 'ApoI-HF®' 'AscI' 'AseI' 'AsiSI' 'AvaI' 'AvaII' 'AvrII' 'BaeGI'
 'BaeI' 'BamHI' 'BamHI-HF®' 'BanI' 'BanII' 'BbsI' 'BbsI-HF®' 'BbvCI'
 'BbvI' 'BccI' 'BceAI' 'BcgI' 'BciVI' 'BclI' 'BclI-HF' 'BcoDI' 'BfaI'
 'BfuAI' 'BglI' 'BglII' 'BlpI' 'BmgBI' 'BmrI' 'BmtI-HF®' 'BpmI' 'Bpu10I'
 'BpuEI' 'BsaAI' 'BsaBI' 'BsaHI' 'BsaI-HF®v2' 'BsaJI' 'BsaWI' 'BsaXI'
 'BseRI' 'BseYI' 'BsgI' 'BsiEI' 'BsiHKAI' 'BsiWI\xa0' 'BsiWI-HF®' 'BslI'
 'BsmAI' 'BsmBI-v2' 'BsmFI' 'BsmI' 'BsoBI' 'Bsp1286I' 'BspCNI' 'BspDI'
 'BspEI' 'BspHI' 'BspMI' 'BspQI' 'BsrBI' 'BsrDI' 'BsrFI-v2' 'BsrGI-HF®'
 'BsrI' 'BssHII' 'BssSI-v2' 'BstAPI' 'BstBI' 'BstEII-HF®' 'BstNI' 'BstUI'
 'BstXI' 'BstYI' 'BstZ17I-HF®' 'Bsu36I' 'BtgI' 'BtgZI' 'BtsCI' 'BtsIMutI'
 'BtsI-v2' 'Cac8I' 'ClaI' 'CspCI' 'CviAII' 'CviKI-1' 'CviQI' 'DdeI' 'DpnI'
 'DpnII' 'DraI' 'DraIII-HF®' 'DrdI' 'EaeI' 'EagI-HF®' 'EarI' 'EciI'
 'Eco53kI' 'EcoNI' 'EcoO109I' 'EcoP15I' 'EcoRI\xa0' 'EcoRI-HF®'
 'EcoRV\xa0' 'EcoRV-HF®' 'Esp3I' 'FatI' 'FauI' 'Fnu4HI' 'FokI' 'FseI'
 'FspI' 'HaeII' 'HaeIII' 'HgaI' 'HhaI' 'HincII' 'HindIII' 'HindIII-HF®'
 'HinfI' 'HinP1I' 'HpaI' 'HpaII' 'HphI' 'Hpy166II' 'Hpy188I' 'Hpy188III'
 'Hpy99I' 'HpyAV' 'HpyCH4III' 'HpyCH4IV' 'HpyCH4V' 'I-CeuI' 'I-SceI'
 'KasI' 'KpnI-HF®' 'LpnPI' 'MboI' 'MboII' 'MfeI-HF®' 'MluCI' 'MluI-HF®'
 'MlyI' 'MmeI' 'MnlI' 'MscI' 'MseI' 'MslI' 'MspA1I' 'MspI' 'MspJI' 'MwoI'
 'NaeI' 'NarI' 'Nb.BbvCI' 'Nb.BsmI' 'Nb.BsrDI' 'Nb.BssSI' 'Nb.BtsI' 'NciI'
 'NcoI\xa0' 'NcoI-HF®' 'NdeI' 'NgoMIV' 'NheI-HF®' 'NlaIII' 'NlaIV'
 'NmeAIII' 'NotI\xa0' 'NotI-HF®' 'NruI-HF®' 'NsiI' 'NsiI-HF®' 'NspI'
 'Nt.AlwI' 'Nt.BbvCI' 'Nt.BsmAI' 'Nt.BspQI' 'Nt.BstNBI' 'Nt.CviPII' 'PacI'
 'PaeR7I' 'PaqCI®' 'PciI' 'PflFI' 'PflMI' 'PI-PspI' 'PI-SceI' 'PleI'
 'PluTI' 'PmeI' 'PmlI' 'PpuMI' 'PshAI' 'PsiI-v2' 'PspGI' 'PspOMI' 'PspXI'
 'PstI' 'PstI-HF®' 'PvuI-HF®' 'PvuII' 'PvuII-HF®' 'RsaI' 'RsrII'
 'SacI-HF®' 'SacII' 'SalI' 'SalI-HF®' 'SapI' 'Sau3AI' 'Sau96I' 'SbfI-HF®'
 'ScaI-HF®' 'ScrFI' 'SexAI' 'SfaNI' 'SfcI' 'SfiI' 'SfoI' 'SgrAI' 'SmaI'
 'SmlI' 'SnaBI' 'SpeI-HF®' 'SphI' 'SphI-HF®' 'SrfI' 'SspI-HF®' 'StuI'
 'StyD4I' 'StyI-HF®' 'SwaI' 'TaqI-v2' 'TfiI' 'TseI' 'Tsp45I' 'TspMI'
 'TspRI' 'Tth111I' 'WarmStart® Nt.BstNBI' 'XbaI' 'XcmI' 'XhoI' 'XmaI'
 'XmnI' 'ZraI' nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan]

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
AatII

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 6, in <module>
    resEnzyme = df['Enzyme'].values.dropna()
AttributeError: 'numpy.ndarray' object has no attribute 'dropna'

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 9, in <module>
    resEnzyme = resEnzyme.dropna()
AttributeError: 'numpy.ndarray' object has no attribute 'dropna'

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 9, in <module>
    resEnzyme = resEnzyme.dropna()
AttributeError: 'numpy.ndarray' object has no attribute 'dropna'

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
[]

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
[]

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
['AatII' 'AbaSI' 'Acc65I' 'AccI' 'AciI' 'AclI' 'AcuI' 'AfeI' 'AflII'
 'AflIII' 'AgeI-HF®' 'AhdI' 'AleI-v2' 'AluI' 'AlwI' 'AlwNI' 'ApaI' 'ApaLI'
 'ApeKI' 'ApoI-HF®' 'AscI' 'AseI' 'AsiSI' 'AvaI' 'AvaII' 'AvrII' 'BaeGI'
 'BaeI' 'BamHI' 'BamHI-HF®' 'BanI' 'BanII' 'BbsI' 'BbsI-HF®' 'BbvCI'
 'BbvI' 'BccI' 'BceAI' 'BcgI' 'BciVI' 'BclI' 'BclI-HF' 'BcoDI' 'BfaI'
 'BfuAI' 'BglI' 'BglII' 'BlpI' 'BmgBI' 'BmrI' 'BmtI-HF®' 'BpmI' 'Bpu10I'
 'BpuEI' 'BsaAI' 'BsaBI' 'BsaHI' 'BsaI-HF®v2' 'BsaJI' 'BsaWI' 'BsaXI'
 'BseRI' 'BseYI' 'BsgI' 'BsiEI' 'BsiHKAI' 'BsiWI\xa0' 'BsiWI-HF®' 'BslI'
 'BsmAI' 'BsmBI-v2' 'BsmFI' 'BsmI' 'BsoBI' 'Bsp1286I' 'BspCNI' 'BspDI'
 'BspEI' 'BspHI' 'BspMI' 'BspQI' 'BsrBI' 'BsrDI' 'BsrFI-v2' 'BsrGI-HF®'
 'BsrI' 'BssHII' 'BssSI-v2' 'BstAPI' 'BstBI' 'BstEII-HF®' 'BstNI' 'BstUI'
 'BstXI' 'BstYI' 'BstZ17I-HF®' 'Bsu36I' 'BtgI' 'BtgZI' 'BtsCI' 'BtsIMutI'
 'BtsI-v2' 'Cac8I' 'ClaI' 'CspCI' 'CviAII' 'CviKI-1' 'CviQI' 'DdeI' 'DpnI'
 'DpnII' 'DraI' 'DraIII-HF®' 'DrdI' 'EaeI' 'EagI-HF®' 'EarI' 'EciI'
 'Eco53kI' 'EcoNI' 'EcoO109I' 'EcoP15I' 'EcoRI\xa0' 'EcoRI-HF®'
 'EcoRV\xa0' 'EcoRV-HF®' 'Esp3I' 'FatI' 'FauI' 'Fnu4HI' 'FokI' 'FseI'
 'FspI' 'HaeII' 'HaeIII' 'HgaI' 'HhaI' 'HincII' 'HindIII' 'HindIII-HF®'
 'HinfI' 'HinP1I' 'HpaI' 'HpaII' 'HphI' 'Hpy166II' 'Hpy188I' 'Hpy188III'
 'Hpy99I' 'HpyAV' 'HpyCH4III' 'HpyCH4IV' 'HpyCH4V' 'I-CeuI' 'I-SceI'
 'KasI' 'KpnI-HF®' 'LpnPI' 'MboI' 'MboII' 'MfeI-HF®' 'MluCI' 'MluI-HF®'
 'MlyI' 'MmeI' 'MnlI' 'MscI' 'MseI' 'MslI' 'MspA1I' 'MspI' 'MspJI' 'MwoI'
 'NaeI' 'NarI' 'Nb.BbvCI' 'Nb.BsmI' 'Nb.BsrDI' 'Nb.BssSI' 'Nb.BtsI' 'NciI'
 'NcoI\xa0' 'NcoI-HF®' 'NdeI' 'NgoMIV' 'NheI-HF®' 'NlaIII' 'NlaIV'
 'NmeAIII' 'NotI\xa0' 'NotI-HF®' 'NruI-HF®' 'NsiI' 'NsiI-HF®' 'NspI'
 'Nt.AlwI' 'Nt.BbvCI' 'Nt.BsmAI' 'Nt.BspQI' 'Nt.BstNBI' 'Nt.CviPII' 'PacI'
 'PaeR7I' 'PaqCI®' 'PciI' 'PflFI' 'PflMI' 'PI-PspI' 'PI-SceI' 'PleI'
 'PluTI' 'PmeI' 'PmlI' 'PpuMI' 'PshAI' 'PsiI-v2' 'PspGI' 'PspOMI' 'PspXI'
 'PstI' 'PstI-HF®' 'PvuI-HF®' 'PvuII' 'PvuII-HF®' 'RsaI' 'RsrII'
 'SacI-HF®' 'SacII' 'SalI' 'SalI-HF®' 'SapI' 'Sau3AI' 'Sau96I' 'SbfI-HF®'
 'ScaI-HF®' 'ScrFI' 'SexAI' 'SfaNI' 'SfcI' 'SfiI' 'SfoI' 'SgrAI' 'SmaI'
 'SmlI' 'SnaBI' 'SpeI-HF®' 'SphI' 'SphI-HF®' 'SrfI' 'SspI-HF®' 'StuI'
 'StyD4I' 'StyI-HF®' 'SwaI' 'TaqI-v2' 'TfiI' 'TseI' 'Tsp45I' 'TspMI'
 'TspRI' 'Tth111I' 'WarmStart® Nt.BstNBI' 'XbaI' 'XcmI' 'XhoI' 'XmaI'
 'XmnI' 'ZraI' nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan nan
 nan nan nan nan nan]

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\core\indexes\base.py", line 3802, in get_loc
    return self._engine.get_loc(casted_key)
  File "pandas\_libs\index.pyx", line 138, in pandas._libs.index.IndexEngine.get_loc
  File "pandas\_libs\index.pyx", line 165, in pandas._libs.index.IndexEngine.get_loc
  File "pandas\_libs\hashtable_class_helper.pxi", line 5745, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas\_libs\hashtable_class_helper.pxi", line 5753, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 0

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 12, in <module>
    if not math.isnan(EnzymeFile[i][0]):
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\core\frame.py", line 3807, in __getitem__
    indexer = self.columns.get_loc(key)
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\core\indexes\base.py", line 3804, in get_loc
    raise KeyError(key) from err
KeyError: 0

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\core\indexes\base.py", line 3802, in get_loc
    return self._engine.get_loc(casted_key)
  File "pandas\_libs\index.pyx", line 138, in pandas._libs.index.IndexEngine.get_loc
  File "pandas\_libs\index.pyx", line 165, in pandas._libs.index.IndexEngine.get_loc
  File "pandas\_libs\hashtable_class_helper.pxi", line 5745, in pandas._libs.hashtable.PyObjectHashTable.get_item
  File "pandas\_libs\hashtable_class_helper.pxi", line 5753, in pandas._libs.hashtable.PyObjectHashTable.get_item
KeyError: 0

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 14, in <module>
    if not math.isnan(EnzymeFile[i][0]):
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\core\frame.py", line 3807, in __getitem__
    indexer = self.columns.get_loc(key)
  File "C:\Users\THINKPAD\AppData\Local\Programs\Python\Python311\Lib\site-packages\pandas\core\indexes\base.py", line 3804, in get_loc
    raise KeyError(key) from err
KeyError: 0

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 13, in <module>
    if not math.isnan(res[i][0]):
TypeError: must be real number, not str

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 13, in <module>
    if not math.isnan(res[i]):
TypeError: must be real number, not str

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 13, in <module>
    if res[i] == nan:
NameError: name 'nan' is not defined

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
[]

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
['AatII', 'AbaSI', 'Acc65I', 'AccI', 'AciI', 'AclI', 'AcuI', 'AfeI', 'AflII', 'AflIII', 'AgeI-HF®', 'AhdI', 'AleI-v2', 'AluI', 'AlwI', 'AlwNI', 'ApaI', 'ApaLI', 'ApeKI', 'ApoI-HF®', 'AscI', 'AseI', 'AsiSI', 'AvaI', 'AvaII', 'AvrII', 'BaeGI', 'BaeI', 'BamHI', 'BamHI-HF®', 'BanI', 'BanII', 'BbsI', 'BbsI-HF®', 'BbvCI', 'BbvI', 'BccI', 'BceAI', 'BcgI', 'BciVI', 'BclI', 'BclI-HF', 'BcoDI', 'BfaI', 'BfuAI', 'BglI', 'BglII', 'BlpI', 'BmgBI', 'BmrI', 'BmtI-HF®', 'BpmI', 'Bpu10I', 'BpuEI', 'BsaAI', 'BsaBI', 'BsaHI', 'BsaI-HF®v2', 'BsaJI', 'BsaWI', 'BsaXI', 'BseRI', 'BseYI', 'BsgI', 'BsiEI', 'BsiHKAI', 'BsiWI\xa0', 'BsiWI-HF®', 'BslI', 'BsmAI', 'BsmBI-v2', 'BsmFI', 'BsmI', 'BsoBI', 'Bsp1286I', 'BspCNI', 'BspDI', 'BspEI', 'BspHI', 'BspMI', 'BspQI', 'BsrBI', 'BsrDI', 'BsrFI-v2', 'BsrGI-HF®', 'BsrI', 'BssHII', 'BssSI-v2', 'BstAPI', 'BstBI', 'BstEII-HF®', 'BstNI', 'BstUI', 'BstXI', 'BstYI', 'BstZ17I-HF®', 'Bsu36I', 'BtgI', 'BtgZI', 'BtsCI', 'BtsIMutI', 'BtsI-v2', 'Cac8I', 'ClaI', 'CspCI', 'CviAII', 'CviKI-1', 'CviQI', 'DdeI', 'DpnI', 'DpnII', 'DraI', 'DraIII-HF®', 'DrdI', 'EaeI', 'EagI-HF®', 'EarI', 'EciI', 'Eco53kI', 'EcoNI', 'EcoO109I', 'EcoP15I', 'EcoRI\xa0', 'EcoRI-HF®', 'EcoRV\xa0', 'EcoRV-HF®', 'Esp3I', 'FatI', 'FauI', 'Fnu4HI', 'FokI', 'FseI', 'FspI', 'HaeII', 'HaeIII', 'HgaI', 'HhaI', 'HincII', 'HindIII', 'HindIII-HF®', 'HinfI', 'HinP1I', 'HpaI', 'HpaII', 'HphI', 'Hpy166II', 'Hpy188I', 'Hpy188III', 'Hpy99I', 'HpyAV', 'HpyCH4III', 'HpyCH4IV', 'HpyCH4V', 'I-CeuI', 'I-SceI', 'KasI', 'KpnI-HF®', 'LpnPI', 'MboI', 'MboII', 'MfeI-HF®', 'MluCI', 'MluI-HF®', 'MlyI', 'MmeI', 'MnlI', 'MscI', 'MseI', 'MslI', 'MspA1I', 'MspI', 'MspJI', 'MwoI', 'NaeI', 'NarI', 'Nb.BbvCI', 'Nb.BsmI', 'Nb.BsrDI', 'Nb.BssSI', 'Nb.BtsI', 'NciI', 'NcoI\xa0', 'NcoI-HF®', 'NdeI', 'NgoMIV', 'NheI-HF®', 'NlaIII', 'NlaIV', 'NmeAIII', 'NotI\xa0', 'NotI-HF®', 'NruI-HF®', 'NsiI', 'NsiI-HF®', 'NspI', 'Nt.AlwI', 'Nt.BbvCI', 'Nt.BsmAI', 'Nt.BspQI', 'Nt.BstNBI', 'Nt.CviPII', 'PacI', 'PaeR7I', 'PaqCI®', 'PciI', 'PflFI', 'PflMI', 'PI-PspI', 'PI-SceI', 'PleI', 'PluTI', 'PmeI', 'PmlI', 'PpuMI', 'PshAI', 'PsiI-v2', 'PspGI', 'PspOMI', 'PspXI', 'PstI', 'PstI-HF®', 'PvuI-HF®', 'PvuII', 'PvuII-HF®', 'RsaI', 'RsrII', 'SacI-HF®', 'SacII', 'SalI', 'SalI-HF®', 'SapI', 'Sau3AI', 'Sau96I', 'SbfI-HF®', 'ScaI-HF®', 'ScrFI', 'SexAI', 'SfaNI', 'SfcI', 'SfiI', 'SfoI', 'SgrAI', 'SmaI', 'SmlI', 'SnaBI', 'SpeI-HF®', 'SphI', 'SphI-HF®', 'SrfI', 'SspI-HF®', 'StuI', 'StyD4I', 'StyI-HF®', 'SwaI', 'TaqI-v2', 'TfiI', 'TseI', 'Tsp45I', 'TspMI', 'TspRI', 'Tth111I', 'WarmStart® Nt.BstNBI', 'XbaI', 'XcmI', 'XhoI', 'XmaI', 'XmnI', 'ZraI', nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan, nan]

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 12, in <module>
    resEnzyme = res[np.logical_not(np.isnan(res))]
TypeError: ufunc 'isnan' not supported for the input types, and the inputs could not be safely coerced to any supported types according to the casting rule ''safe''

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
Traceback (most recent call last):
  File "C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py", line 12, in <module>
    resEnzyme = res.remove(np.nan)
AttributeError: 'numpy.ndarray' object has no attribute 'remove'

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
['AatII', 'AbaSI', 'Acc65I', 'AccI', 'AciI', 'AclI', 'AcuI', 'AfeI', 'AflII', 'AflIII', 'AgeI-HF®', 'AhdI', 'AleI-v2', 'AluI', 'AlwI', 'AlwNI', 'ApaI', 'ApaLI', 'ApeKI', 'ApoI-HF®', 'AscI', 'AseI', 'AsiSI', 'AvaI', 'AvaII', 'AvrII', 'BaeGI', 'BaeI', 'BamHI', 'BamHI-HF®', 'BanI', 'BanII', 'BbsI', 'BbsI-HF®', 'BbvCI', 'BbvI', 'BccI', 'BceAI', 'BcgI', 'BciVI', 'BclI', 'BclI-HF', 'BcoDI', 'BfaI', 'BfuAI', 'BglI', 'BglII', 'BlpI', 'BmgBI', 'BmrI', 'BmtI-HF®', 'BpmI', 'Bpu10I', 'BpuEI', 'BsaAI', 'BsaBI', 'BsaHI', 'BsaI-HF®v2', 'BsaJI', 'BsaWI', 'BsaXI', 'BseRI', 'BseYI', 'BsgI', 'BsiEI', 'BsiHKAI', 'BsiWI\xa0', 'BsiWI-HF®', 'BslI', 'BsmAI', 'BsmBI-v2', 'BsmFI', 'BsmI', 'BsoBI', 'Bsp1286I', 'BspCNI', 'BspDI', 'BspEI', 'BspHI', 'BspMI', 'BspQI', 'BsrBI', 'BsrDI', 'BsrFI-v2', 'BsrGI-HF®', 'BsrI', 'BssHII', 'BssSI-v2', 'BstAPI', 'BstBI', 'BstEII-HF®', 'BstNI', 'BstUI', 'BstXI', 'BstYI', 'BstZ17I-HF®', 'Bsu36I', 'BtgI', 'BtgZI', 'BtsCI', 'BtsIMutI', 'BtsI-v2', 'Cac8I', 'ClaI', 'CspCI', 'CviAII', 'CviKI-1', 'CviQI', 'DdeI', 'DpnI', 'DpnII', 'DraI', 'DraIII-HF®', 'DrdI', 'EaeI', 'EagI-HF®', 'EarI', 'EciI', 'Eco53kI', 'EcoNI', 'EcoO109I', 'EcoP15I', 'EcoRI\xa0', 'EcoRI-HF®', 'EcoRV\xa0', 'EcoRV-HF®', 'Esp3I', 'FatI', 'FauI', 'Fnu4HI', 'FokI', 'FseI', 'FspI', 'HaeII', 'HaeIII', 'HgaI', 'HhaI', 'HincII', 'HindIII', 'HindIII-HF®', 'HinfI', 'HinP1I', 'HpaI', 'HpaII', 'HphI', 'Hpy166II', 'Hpy188I', 'Hpy188III', 'Hpy99I', 'HpyAV', 'HpyCH4III', 'HpyCH4IV', 'HpyCH4V', 'I-CeuI', 'I-SceI', 'KasI', 'KpnI-HF®', 'LpnPI', 'MboI', 'MboII', 'MfeI-HF®', 'MluCI', 'MluI-HF®', 'MlyI', 'MmeI', 'MnlI', 'MscI', 'MseI', 'MslI', 'MspA1I', 'MspI', 'MspJI', 'MwoI', 'NaeI', 'NarI', 'Nb.BbvCI', 'Nb.BsmI', 'Nb.BsrDI', 'Nb.BssSI', 'Nb.BtsI', 'NciI', 'NcoI\xa0', 'NcoI-HF®', 'NdeI', 'NgoMIV', 'NheI-HF®', 'NlaIII', 'NlaIV', 'NmeAIII', 'NotI\xa0', 'NotI-HF®', 'NruI-HF®', 'NsiI', 'NsiI-HF®', 'NspI', 'Nt.AlwI', 'Nt.BbvCI', 'Nt.BsmAI', 'Nt.BspQI', 'Nt.BstNBI', 'Nt.CviPII', 'PacI', 'PaeR7I', 'PaqCI®', 'PciI', 'PflFI', 'PflMI', 'PI-PspI', 'PI-SceI', 'PleI', 'PluTI', 'PmeI', 'PmlI', 'PpuMI', 'PshAI', 'PsiI-v2', 'PspGI', 'PspOMI', 'PspXI', 'PstI', 'PstI-HF®', 'PvuI-HF®', 'PvuII', 'PvuII-HF®', 'RsaI', 'RsrII', 'SacI-HF®', 'SacII', 'SalI', 'SalI-HF®', 'SapI', 'Sau3AI', 'Sau96I', 'SbfI-HF®', 'ScaI-HF®', 'ScrFI', 'SexAI', 'SfaNI', 'SfcI', 'SfiI', 'SfoI', 'SgrAI', 'SmaI', 'SmlI', 'SnaBI', 'SpeI-HF®', 'SphI', 'SphI-HF®', 'SrfI', 'SspI-HF®', 'StuI', 'StyD4I', 'StyI-HF®', 'SwaI', 'TaqI-v2', 'TfiI', 'TseI', 'Tsp45I', 'TspMI', 'TspRI', 'Tth111I', 'WarmStart® Nt.BstNBI', 'XbaI', 'XcmI', 'XhoI', 'XmaI', 'XmnI', 'ZraI']

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
['AatII', 'AbaSI', 'Acc65I', 'AccI', 'AciI', 'AclI', 'AcuI', 'AfeI', 'AflII', 'AflIII', 'AgeI-HF®', 'AhdI', 'AleI-v2', 'AluI', 'AlwI', 'AlwNI', 'ApaI', 'ApaLI', 'ApeKI', 'ApoI-HF®', 'AscI', 'AseI', 'AsiSI', 'AvaI', 'AvaII', 'AvrII', 'BaeGI', 'BaeI', 'BamHI', 'BamHI-HF®', 'BanI', 'BanII', 'BbsI', 'BbsI-HF®', 'BbvCI', 'BbvI', 'BccI', 'BceAI', 'BcgI', 'BciVI', 'BclI', 'BclI-HF', 'BcoDI', 'BfaI', 'BfuAI', 'BglI', 'BglII', 'BlpI', 'BmgBI', 'BmrI', 'BmtI-HF®', 'BpmI', 'Bpu10I', 'BpuEI', 'BsaAI', 'BsaBI', 'BsaHI', 'BsaI-HF®v2', 'BsaJI', 'BsaWI', 'BsaXI', 'BseRI', 'BseYI', 'BsgI', 'BsiEI', 'BsiHKAI', 'BsiWI\xa0', 'BsiWI-HF®', 'BslI', 'BsmAI', 'BsmBI-v2', 'BsmFI', 'BsmI', 'BsoBI', 'Bsp1286I', 'BspCNI', 'BspDI', 'BspEI', 'BspHI', 'BspMI', 'BspQI', 'BsrBI', 'BsrDI', 'BsrFI-v2', 'BsrGI-HF®', 'BsrI', 'BssHII', 'BssSI-v2', 'BstAPI', 'BstBI', 'BstEII-HF®', 'BstNI', 'BstUI', 'BstXI', 'BstYI', 'BstZ17I-HF®', 'Bsu36I', 'BtgI', 'BtgZI', 'BtsCI', 'BtsIMutI', 'BtsI-v2', 'Cac8I', 'ClaI', 'CspCI', 'CviAII', 'CviKI-1', 'CviQI', 'DdeI', 'DpnI', 'DpnII', 'DraI', 'DraIII-HF®', 'DrdI', 'EaeI', 'EagI-HF®', 'EarI', 'EciI', 'Eco53kI', 'EcoNI', 'EcoO109I', 'EcoP15I', 'EcoRI\xa0', 'EcoRI-HF®', 'EcoRV\xa0', 'EcoRV-HF®', 'Esp3I', 'FatI', 'FauI', 'Fnu4HI', 'FokI', 'FseI', 'FspI', 'HaeII', 'HaeIII', 'HgaI', 'HhaI', 'HincII', 'HindIII', 'HindIII-HF®', 'HinfI', 'HinP1I', 'HpaI', 'HpaII', 'HphI', 'Hpy166II', 'Hpy188I', 'Hpy188III', 'Hpy99I', 'HpyAV', 'HpyCH4III', 'HpyCH4IV', 'HpyCH4V', 'I-CeuI', 'I-SceI', 'KasI', 'KpnI-HF®', 'LpnPI', 'MboI', 'MboII', 'MfeI-HF®', 'MluCI', 'MluI-HF®', 'MlyI', 'MmeI', 'MnlI', 'MscI', 'MseI', 'MslI', 'MspA1I', 'MspI', 'MspJI', 'MwoI', 'NaeI', 'NarI', 'Nb.BbvCI', 'Nb.BsmI', 'Nb.BsrDI', 'Nb.BssSI', 'Nb.BtsI', 'NciI', 'NcoI\xa0', 'NcoI-HF®', 'NdeI', 'NgoMIV', 'NheI-HF®', 'NlaIII', 'NlaIV', 'NmeAIII', 'NotI\xa0', 'NotI-HF®', 'NruI-HF®', 'NsiI', 'NsiI-HF®', 'NspI', 'Nt.AlwI', 'Nt.BbvCI', 'Nt.BsmAI', 'Nt.BspQI', 'Nt.BstNBI', 'Nt.CviPII', 'PacI', 'PaeR7I', 'PaqCI®', 'PciI', 'PflFI', 'PflMI', 'PI-PspI', 'PI-SceI', 'PleI', 'PluTI', 'PmeI', 'PmlI', 'PpuMI', 'PshAI', 'PsiI-v2', 'PspGI', 'PspOMI', 'PspXI', 'PstI', 'PstI-HF®', 'PvuI-HF®', 'PvuII', 'PvuII-HF®', 'RsaI', 'RsrII', 'SacI-HF®', 'SacII', 'SalI', 'SalI-HF®', 'SapI', 'Sau3AI', 'Sau96I', 'SbfI-HF®', 'ScaI-HF®', 'ScrFI', 'SexAI', 'SfaNI', 'SfcI', 'SfiI', 'SfoI', 'SgrAI', 'SmaI', 'SmlI', 'SnaBI', 'SpeI-HF®', 'SphI', 'SphI-HF®', 'SrfI', 'SspI-HF®', 'StuI', 'StyD4I', 'StyI-HF®', 'SwaI', 'TaqI-v2', 'TfiI', 'TseI', 'Tsp45I', 'TspMI', 'TspRI', 'Tth111I', 'WarmStart® Nt.BstNBI', 'XbaI', 'XcmI', 'XhoI', 'XmaI', 'XmnI', 'ZraI']

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
['AatII', 'AbaSI', 'Acc65I', 'AccI', 'AciI', 'AclI', 'AcuI', 'AfeI', 'AflII', 'AflIII', 'AgeI-HF®', 'AhdI', 'AleI-v2', 'AluI', 'AlwI', 'AlwNI', 'ApaI', 'ApaLI', 'ApeKI', 'ApoI-HF®', 'AscI', 'AseI', 'AsiSI', 'AvaI', 'AvaII', 'AvrII', 'BaeGI', 'BaeI', 'BamHI', 'BamHI-HF®', 'BanI', 'BanII', 'BbsI', 'BbsI-HF®', 'BbvCI', 'BbvI', 'BccI', 'BceAI', 'BcgI', 'BciVI', 'BclI', 'BclI-HF', 'BcoDI', 'BfaI', 'BfuAI', 'BglI', 'BglII', 'BlpI', 'BmgBI', 'BmrI', 'BmtI-HF®', 'BpmI', 'Bpu10I', 'BpuEI', 'BsaAI', 'BsaBI', 'BsaHI', 'BsaI-HF®v2', 'BsaJI', 'BsaWI', 'BsaXI', 'BseRI', 'BseYI', 'BsgI', 'BsiEI', 'BsiHKAI', 'BsiWI\xa0', 'BsiWI-HF®', 'BslI', 'BsmAI', 'BsmBI-v2', 'BsmFI', 'BsmI', 'BsoBI', 'Bsp1286I', 'BspCNI', 'BspDI', 'BspEI', 'BspHI', 'BspMI', 'BspQI', 'BsrBI', 'BsrDI', 'BsrFI-v2', 'BsrGI-HF®', 'BsrI', 'BssHII', 'BssSI-v2', 'BstAPI', 'BstBI', 'BstEII-HF®', 'BstNI', 'BstUI', 'BstXI', 'BstYI', 'BstZ17I-HF®', 'Bsu36I', 'BtgI', 'BtgZI', 'BtsCI', 'BtsIMutI', 'BtsI-v2', 'Cac8I', 'ClaI', 'CspCI', 'CviAII', 'CviKI-1', 'CviQI', 'DdeI', 'DpnI', 'DpnII', 'DraI', 'DraIII-HF®', 'DrdI', 'EaeI', 'EagI-HF®', 'EarI', 'EciI', 'Eco53kI', 'EcoNI', 'EcoO109I', 'EcoP15I', 'EcoRI\xa0', 'EcoRI-HF®', 'EcoRV\xa0', 'EcoRV-HF®', 'Esp3I', 'FatI', 'FauI', 'Fnu4HI', 'FokI', 'FseI', 'FspI', 'HaeII', 'HaeIII', 'HgaI', 'HhaI', 'HincII', 'HindIII', 'HindIII-HF®', 'HinfI', 'HinP1I', 'HpaI', 'HpaII', 'HphI', 'Hpy166II', 'Hpy188I', 'Hpy188III', 'Hpy99I', 'HpyAV', 'HpyCH4III', 'HpyCH4IV', 'HpyCH4V', 'I-CeuI', 'I-SceI', 'KasI', 'KpnI-HF®', 'LpnPI', 'MboI', 'MboII', 'MfeI-HF®', 'MluCI', 'MluI-HF®', 'MlyI', 'MmeI', 'MnlI', 'MscI', 'MseI', 'MslI', 'MspA1I', 'MspI', 'MspJI', 'MwoI', 'NaeI', 'NarI', 'Nb.BbvCI', 'Nb.BsmI', 'Nb.BsrDI', 'Nb.BssSI', 'Nb.BtsI', 'NciI', 'NcoI\xa0', 'NcoI-HF®', 'NdeI', 'NgoMIV', 'NheI-HF®', 'NlaIII', 'NlaIV', 'NmeAIII', 'NotI\xa0', 'NotI-HF®', 'NruI-HF®', 'NsiI', 'NsiI-HF®', 'NspI', 'Nt.AlwI', 'Nt.BbvCI', 'Nt.BsmAI', 'Nt.BspQI', 'Nt.BstNBI', 'Nt.CviPII', 'PacI', 'PaeR7I', 'PaqCI®', 'PciI', 'PflFI', 'PflMI', 'PI-PspI', 'PI-SceI', 'PleI', 'PluTI', 'PmeI', 'PmlI', 'PpuMI', 'PshAI', 'PsiI-v2', 'PspGI', 'PspOMI', 'PspXI', 'PstI', 'PstI-HF®', 'PvuI-HF®', 'PvuII', 'PvuII-HF®', 'RsaI', 'RsrII', 'SacI-HF®', 'SacII', 'SalI', 'SalI-HF®', 'SapI', 'Sau3AI', 'Sau96I', 'SbfI-HF®', 'ScaI-HF®', 'ScrFI', 'SexAI', 'SfaNI', 'SfcI', 'SfiI', 'SfoI', 'SgrAI', 'SmaI', 'SmlI', 'SnaBI', 'SpeI-HF®', 'SphI', 'SphI-HF®', 'SrfI', 'SspI-HF®', 'StuI', 'StyD4I', 'StyI-HF®', 'SwaI', 'TaqI-v2', 'TfiI', 'TseI', 'Tsp45I', 'TspMI', 'TspRI', 'Tth111I', 'WarmStart® Nt.BstNBI', 'XbaI', 'XcmI', 'XhoI', 'XmaI', 'XmnI', 'ZraI']

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
['AatII', 'AbaSI', 'Acc65I', 'AccI', 'AciI', 'AclI', 'AcuI', 'AfeI', 'AflII', 'AflIII', 'AgeI-HF®', 'AhdI', 'AleI-v2', 'AluI', 'AlwI', 'AlwNI', 'ApaI', 'ApaLI', 'ApeKI', 'ApoI-HF®', 'AscI', 'AseI', 'AsiSI', 'AvaI', 'AvaII', 'AvrII', 'BaeGI', 'BaeI', 'BamHI', 'BamHI-HF®', 'BanI', 'BanII', 'BbsI', 'BbsI-HF®', 'BbvCI', 'BbvI', 'BccI', 'BceAI', 'BcgI', 'BciVI', 'BclI', 'BclI-HF', 'BcoDI', 'BfaI', 'BfuAI', 'BglI', 'BglII', 'BlpI', 'BmgBI', 'BmrI', 'BmtI-HF®', 'BpmI', 'Bpu10I', 'BpuEI', 'BsaAI', 'BsaBI', 'BsaHI', 'BsaI-HF®v2', 'BsaJI', 'BsaWI', 'BsaXI', 'BseRI', 'BseYI', 'BsgI', 'BsiEI', 'BsiHKAI', 'BsiWI\xa0', 'BsiWI-HF®', 'BslI', 'BsmAI', 'BsmBI-v2', 'BsmFI', 'BsmI', 'BsoBI', 'Bsp1286I', 'BspCNI', 'BspDI', 'BspEI', 'BspHI', 'BspMI', 'BspQI', 'BsrBI', 'BsrDI', 'BsrFI-v2', 'BsrGI-HF®', 'BsrI', 'BssHII', 'BssSI-v2', 'BstAPI', 'BstBI', 'BstEII-HF®', 'BstNI', 'BstUI', 'BstXI', 'BstYI', 'BstZ17I-HF®', 'Bsu36I', 'BtgI', 'BtgZI', 'BtsCI', 'BtsIMutI', 'BtsI-v2', 'Cac8I', 'ClaI', 'CspCI', 'CviAII', 'CviKI-1', 'CviQI', 'DdeI', 'DpnI', 'DpnII', 'DraI', 'DraIII-HF®', 'DrdI', 'EaeI', 'EagI-HF®', 'EarI', 'EciI', 'Eco53kI', 'EcoNI', 'EcoO109I', 'EcoP15I', 'EcoRI\xa0', 'EcoRI-HF®', 'EcoRV\xa0', 'EcoRV-HF®', 'Esp3I', 'FatI', 'FauI', 'Fnu4HI', 'FokI', 'FseI', 'FspI', 'HaeII', 'HaeIII', 'HgaI', 'HhaI', 'HincII', 'HindIII', 'HindIII-HF®', 'HinfI', 'HinP1I', 'HpaI', 'HpaII', 'HphI', 'Hpy166II', 'Hpy188I', 'Hpy188III', 'Hpy99I', 'HpyAV', 'HpyCH4III', 'HpyCH4IV', 'HpyCH4V', 'I-CeuI', 'I-SceI', 'KasI', 'KpnI-HF®', 'LpnPI', 'MboI', 'MboII', 'MfeI-HF®', 'MluCI', 'MluI-HF®', 'MlyI', 'MmeI', 'MnlI', 'MscI', 'MseI', 'MslI', 'MspA1I', 'MspI', 'MspJI', 'MwoI', 'NaeI', 'NarI', 'Nb.BbvCI', 'Nb.BsmI', 'Nb.BsrDI', 'Nb.BssSI', 'Nb.BtsI', 'NciI', 'NcoI\xa0', 'NcoI-HF®', 'NdeI', 'NgoMIV', 'NheI-HF®', 'NlaIII', 'NlaIV', 'NmeAIII', 'NotI\xa0', 'NotI-HF®', 'NruI-HF®', 'NsiI', 'NsiI-HF®', 'NspI', 'Nt.AlwI', 'Nt.BbvCI', 'Nt.BsmAI', 'Nt.BspQI', 'Nt.BstNBI', 'Nt.CviPII', 'PacI', 'PaeR7I', 'PaqCI®', 'PciI', 'PflFI', 'PflMI', 'PI-PspI', 'PI-SceI', 'PleI', 'PluTI', 'PmeI', 'PmlI', 'PpuMI', 'PshAI', 'PsiI-v2', 'PspGI', 'PspOMI', 'PspXI', 'PstI', 'PstI-HF®', 'PvuI-HF®', 'PvuII', 'PvuII-HF®', 'RsaI', 'RsrII', 'SacI-HF®', 'SacII', 'SalI', 'SalI-HF®', 'SapI', 'Sau3AI', 'Sau96I', 'SbfI-HF®', 'ScaI-HF®', 'ScrFI', 'SexAI', 'SfaNI', 'SfcI', 'SfiI', 'SfoI', 'SgrAI', 'SmaI', 'SmlI', 'SnaBI', 'SpeI-HF®', 'SphI', 'SphI-HF®', 'SrfI', 'SspI-HF®', 'StuI', 'StyD4I', 'StyI-HF®', 'SwaI', 'TaqI-v2', 'TfiI', 'TseI', 'Tsp45I', 'TspMI', 'TspRI', 'Tth111I', 'WarmStart® Nt.BstNBI', 'XbaI', 'XcmI', 'XhoI', 'XmaI', 'XmnI', 'ZraI']
['GACGTC', 'CNNNNNNNNNNNNNNNNNNNNG', 'GGTACC', 'GTMKAC', 'CCGC', 'AACGTT', 'CTGAAG', 'AGCGCT', 'CTTAAG', 'ACRYGT', 'ACCGGT', 'GACNNNNNGTC', 'CACNNNNGTG', 'AGCT', 'GGATC', 'CAGNNNCTG', 'GGGCCC', 'GTGCAC', 'GCWGC', 'RAATTY', 'GGCGCGCC', 'ATTAAT', 'GCGATCGC', 'CYCGRG', 'GGWCC', 'CCTAGG', 'GKGCMC', 'ACNNNNGTAYC', 'GGATCC', 'GGATCC', 'GGYRCC', 'GRGCYC', 'GAAGAC', 'GAAGAC', 'CCTCAGC', 'GCAGC', 'CCATC', 'ACGGC', 'CGANNNNNNTGC', 'GTATCC', 'TGATCA', 'TGATCA', 'GTCTC', 'CTAG', 'ACCTGC', 'GCCNNNNNGGC', 'AGATCT', 'GCTNAGC', 'CACGTC', 'ACTGGG', 'GCTAGC', 'CTGGAG', 'CCTNAGC', 'CTTGAG', 'YACGTR', 'GATNNNNATC', 'GRCGYC', 'GGTCTC', 'CCNNGG', 'WCCGGW', 'ACNNNNNCTCC', 'GAGGAG', 'CCCAGC', 'GTGCAG', 'CGRYCG', 'GWGCWC', 'CGTACG', 'CGTACG', 'CCNNNNNNNGG', 'GTCTC', 'CGTCTC', 'GGGAC', 'GAATGC', 'CYCGRG', 'GDGCHC', 'CTCAG', 'ATCGAT', 'TCCGGA', 'TCATGA', 'ACCTGC', 'GCTCTTC', 'CCGCTC', 'GCAATG', 'RCCGGY', 'TGTACA', 'ACTGG', 'GCGCGC', 'CACGAG', 'GCANNNNNTGC', 'TTCGAA', 'GGTNACC', 'CCWGG', 'CGCG', 'CCANNNNNNTGG', 'RGATCY', 'GTATAC', 'CCTNAGG', 'CCRYGG', 'GCGATG', 'GGATG', 'CAGTG', 'GCAGTG', 'GCNNGC', 'ATCGAT', 'CAANNNNNGTGG', 'CATG', 'RGCY', 'GTAC', 'CTNAG', 'GATC', 'GATC', 'TTTAAA', 'CACNNNGTG', 'GACNNNNNNGTC', 'YGGCCR', 'CGGCCG', 'CTCTTC', 'GGCGGA', 'GAGCTC', 'CCTNNNNNAGG', 'RGGNCCY', 'CAGCAG', 'GAATTC', 'GAATTC', 'GATATC', 'GATATC', 'CGTCTC', 'CATG', 'CCCGC', 'GCNGC', 'GGATG', 'GGCCGGCC', 'TGCGCA', 'RGCGCY', 'GGCC', 'GACGC', 'GCGC', 'GTYRAC', 'AAGCTT', 'AAGCTT', 'GANTC', 'GCGC', 'GTTAAC', 'CCGG', 'GGTGA', 'GTNNAC', 'TCNGA', 'TCNNGA', 'CGWCG', 'CCTTC', 'ACNGT', 'ACGT', 'TGCA', 'TAACTATAACGGTCCTAAGGTAGCGAA', 'TAGGGATAACAGGGTAAT', 'GGCGCC', 'GGTACC', 'CCDG', 'GATC', 'GAAGA', 'CAATTG', 'AATT', 'ACGCGT', 'GAGTC', 'TCCRAC', 'CCTC', 'TGGCCA', 'TTAA', 'CAYNNNNRTG', 'CMGCKG', 'CCGG', 'CNNR', 'GCNNNNNNNGC', 'GCCGGC', 'GGCGCC', 'CCTCAGC', 'GAATGC', 'GCAATG', 'CACGAG', 'GCAGTG', 'CCSGG', 'CCATGG', 'CCATGG', 'CATATG', 'GCCGGC', 'GCTAGC', 'CATG', 'GGNNCC', 'GCCGAG', 'GCGGCCGC', 'GCGGCCGC', 'TCGCGA', 'ATGCAT', 'ATGCAT', 'RCATGY', 'GGATC', 'CCTCAGC', 'GTCTC', 'GCTCTTC', 'GAGTC', 'CCD', 'TTAATTAA', 'CTCGAG', 'CACCTGC', 'ACATGT', 'GACNNNGTC', 'CCANNNNNTGG', 'TGGCAAACAGCTATTATGGGTATTATGGGT', 'ATCTATGTCGGGTGCGGAGAAAGAGGTAAT', 'GAGTC', 'GGCGCC', 'GTTTAAAC', 'CACGTG', 'RGGWCCY', 'GACNNNNGTC', 'TTATAA', 'CCWGG', 'GGGCCC', 'VCTCGAGB', 'CTGCAG', 'CTGCAG', 'CGATCG', 'CAGCTG', 'CAGCTG', 'GTAC', 'CGGWCCG', 'GAGCTC', 'CCGCGG', 'GTCGAC', 'GTCGAC', 'GCTCTTC', 'GATC', 'GGNCC', 'CCTGCAGG', 'AGTACT', 'CCNGG', 'ACCWGGT', 'GCATC', 'CTRYAG', 'GGCCNNNNNGGCC', 'GGCGCC', 'CRCCGGYG', 'CCCGGG', 'CTYRAG', 'TACGTA', 'ACTAGT', 'GCATGC', 'GCATGC', 'GCCCGGGC', 'AATATT', 'AGGCCT', 'CCNGG', 'CCWWGG', 'ATTTAAAT', 'TCGA', 'GAWTC', 'GCWGC', 'GTSAC', 'CCCGGG', 'NNCASTGNN', 'GACNNNGTC', 'GAGTC', 'TCTAGA', 'CCANNNNNNNNNTGG', 'CTCGAG', 'CCCGGG', 'GAANNNNTTC', 'GACGTC']

= RESTART: C:\Users\THINKPAD\Documents\iGEM 23 ResEnzyme Modification\TestFile.py
268
268
"N" in "Net"
  
True
"N" in"Ket"
  
False
if "N" in "Net":
  print("yes")

  
yes
aminoAcids = ['A','R','N','D','C','E','Q','G','H','I','L','K','M','F','P','S','T','W','Y','V']
  
for i in aminoAcids:
  print(i)

  
A
R
N
D
C
E
Q
G
H
I
L
K
M
F
P
S
T
W
Y
V
len(aminoAcids)
  
20
np.where(arr=='R)
         
SyntaxError: incomplete input
np.where(aminoAcids=='R')
         
(array([], dtype=int64),)
np.where(arr==2)[0]
         
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    np.where(arr==2)[0]
NameError: name 'arr' is not defined
np.where(aminoAcids=='R')[]
         
SyntaxError: incomplete input
np.where(aminoAcids=='R')[0]
         
array([], dtype=int64)
np.where(aminoAcids=='R')[0][0]
         
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    np.where(aminoAcids=='R')[0][0]
IndexError: index 0 is out of bounds for axis 0 with size 0
aminoAcids = np.array(['A','R','N','D','C','E','Q','G','H','I','L','K','M','F','P','S','T','W','Y','V'])
         
np.where(aminoAcids=='R')[0][0]
         
1
len(aminoAcids)
         
20
A = ["GCT", "GCC", "GCA", "GCG"]               #Ala
R = ["CGT", "CGC", "CGA", "CGG", "AGA", "AGG"] #Arg
N = ["AAT", "AAC"]                             #Asn
D = ["GAT", "GAC"]                             #Asp
C = ["TGT", "TGC"]                             #Cys
E = ["GAA", "GAG"]                             #Glu
Q = ["CAA", "CAG"]                             #Gln
G = ["GGT", "GGC", "GGA", "GGG"]               #Gly
H = ["CAT", "CAC"]                             #His
I = ["ATT", "ATC", "ATA"]                      #Ile
L = ["TTA", "TTG", "CTT", "CTC", "CTA", "CTG"] #Leu
K = ["AAA","AAG"]                              #Lys
M = ["ATG"]                                    #Met
F = ["TTT", "TTC"]                             #Phe
P = ["CCT", "CCC", "CCA", "CCG"]               #Pro
S = ["TCT", "TCC", "TCA", "TCG", "AGT", "AGC"] #Ser
T = ["ACT", "ACC", "ACA", "ACG"]               #Thr
W = ["TGG"]                                    #Trp
Y = ["TAT", "TAC"]                             #Tyr
V = ["GTT", "GTC", "GTA", "GTG"]               #Val
         
SyntaxError: multiple statements found while compiling a single statement
A = ["GCT", "GCC", "GCA", "GCG"]               
R = ["CGT", "CGC", "CGA", "CGG", "AGA", "AGG"] 
N = ["AAT", "AAC"]                             
D = ["GAT", "GAC"]                             
C = ["TGT", "TGC"]                             
E = ["GAA", "GAG"]                             
Q = ["CAA", "CAG"]                             
G = ["GGT", "GGC", "GGA", "GGG"]               
H = ["CAT", "CAC"]                             
I = ["ATT", "ATC", "ATA"]                      
L = ["TTA", "TTG", "CTT", "CTC", "CTA", "CTG"] 
K = ["AAA","AAG"]                              
M = ["ATG"]                                    
F = ["TTT", "TTC"]                             
P = ["CCT", "CCC", "CCA", "CCG"]               
S = ["TCT", "TCC", "TCA", "TCG", "AGT", "AGC"] 
T = ["ACT", "ACC", "ACA", "ACG"]               
W = ["TGG"]                                    
Y = ["TAT", "TAC"]                             
V = ["GTT", "GTC", "GTA", "GTG"]
         
SyntaxError: multiple statements found while compiling a single statement
A = ["GCT", "GCC", "GCA", "GCG"]
         
R = ["CGT", "CGC", "CGA", "CGG", "AGA", "AGG"]
         
R = ["CGT", "CGC", "CGA", "CGG", "AGA", "AGG"]
         
sey = [A,R]
         
for i in A:
         print(i)

         
GCT
GCC
GCA
GCG
for i in sey[0]:
         print(i)

         
GCT
GCC
GCA
GCG
string = "geeks for geeks geeks geeks geeks"
         
string.replace("e", "a")
         
'gaaks for gaaks gaaks gaaks gaaks'
print(string)
         
geeks for geeks geeks geeks geeks
se = string.replace("e", "a")
         
print(se)
         
gaaks for gaaks gaaks gaaks gaaks
recogSiteCode = 'ARTV"
         
SyntaxError: incomplete input
recogSiteCode = 'ARTV'
         
seq2modify = 'GCGATGTA'
         
aminoAcids = np.array(['A','R','N','D','C','E','Q','G','H','I','L','K','M','F','P','S','T','W','Y','V'])

aminoAcidsArray = [A,R,N,D,C,E,Q,G,H,I,L,K,M,F,P,S,T,W,Y,V]
         
Traceback (most recent call last):
  File "<pyshell#40>", line 1, in <module>
    aminoAcidsArray = [A,R,N,D,C,E,Q,G,H,I,L,K,M,F,P,S,T,W,Y,V]
NameError: name 'N' is not defined
N = ["AAT", "AAC"]
         
D = ["GAT", "GAC"]
         
C = ["TGT", "TGC"]
         
E = ["GAA", "GAG"]
         
Q = ["CAA", "CAG"]
         
G = ["GGT", "GGC", "GGA", "GGG"]
         
H = ["CAT", "CAC"]
         
I = ["ATT", "ATC", "ATA"]
         
L = ["TTA", "TTG", "CTT", "CTC", "CTA", "CTG"]
         
K = ["AAA","AAG"]
         
M = ["ATG"]
         
F = ["TTT", "TTC"]
         
P = ["CCT", "CCC", "CCA", "CCG"]
         
S = ["TCT", "TCC", "TCA", "TCG", "AGT", "AGC"]
         
T = ["ACT", "ACC", "ACA", "ACG"]
         
W = ["TGG"]
         
Y = ["TAT", "TAC"]
         
V = ["GTT", "GTC", "GTA", "GTG"]
         
aminoAcids = np.array(['A','R','N','D','C','E','Q','G','H','I','L','K','M','F','P','S','T','W','Y','V'])
aminoAcidsArray = [A,R,N,D,C,E,Q,G,H,I,L,K,M,F,P,S,T,W,Y,V]
         
SyntaxError: multiple statements found while compiling a single statement
aminoAcids = np.array(['A','R','N','D','C','E','Q','G','H','I','L','K','M','F','P','S','T','W','Y','V'])
         
aminoAcidsArray = [A,R,N,D,C,E,Q,G,H,I,L,K,M,F,P,S,T,W,Y,V]
         
for i in aminoAcids:
            if i in recogSiteCode:
                aminoAIndex = np.where(aminoAcids==i)[0][0]
                for j in aminoAcidsArray[aminoAIndex]:
                    if j in seq2modify:
                        recogSiteCode = recogSiteCode.replace(i, j)
print(recogSiteCode)
         
SyntaxError: invalid syntax
for i in aminoAcids:
    if i in recogSiteCode:
        aminoAIndex = np.where(aminoAcids==i)[0][0]
        for j in aminoAcidsArray[aminoAIndex]:
            if j in seq2modify:
                recogSiteCode = recogSiteCode.replace(i, j)
print(recogSiteCode)
         
SyntaxError: invalid syntax
for i in aminoAcids:
    if i in recogSiteCode:
        aminoAIndex = np.where(aminoAcids==i)[0][0]
        for j in aminoAcidsArray[aminoAIndex]:
            if j in seq2modify:
                recogSiteCode = recogSiteCode.replace(i, j)

         
print(recogSiteCode)
         
GTGTGTGTGATGTA
recogSiteCode = 'ARTV'
         
for i in aminoAcids:
    if i in recogSiteCode:
        aminoAIndex = np.where(aminoAcids==i)[0][0]
        for j in aminoAcidsArray[aminoAIndex]:
            if j in seq2modify:
                recogSiteCode = recogSiteCode.replace(i, j)

         
print(recogSiteCode)
         
GTGTGTGTGATGTA
Ala = ["GCT", "GCC", "GCA", "GCG"]
         
C = ["TGT", "TGC"]
         
KeyboardInterrupt
Cys = ["TGT", "TGC"]
         
Gly = ["GGT", "GGC", "GGA", "GGG"]
         
Thr = ["ACT", "ACC", "ACA", "ACG"]
         
aminoAcidsArray = [Ala,R,N,D,Cys,E,Q,Gly,H,I,L,K,M,F,P,S,Thr,W,Y,V]
         
recogSiteCode = 'ARTV'
         
for i in aminoAcids:
    if i in recogSiteCode:
        aminoAIndex = np.where(aminoAcids==i)[0][0]
        for j in aminoAcidsArray[aminoAIndex]:
            if j in seq2modify:
                recogSiteCode = recogSiteCode.replace(i, j)

         
print(recogSiteCode)
         
GTGTGTGTGATGTA
recogSiteCode[0] = 'f'
         
Traceback (most recent call last):
  File "<pyshell#83>", line 1, in <module>
    recogSiteCode[0] = 'f'
TypeError: 'str' object does not support item assignment
print(recogSiteCode[2:])
         
GTGTGTGATGTA
R = ['A', 'G'] #Purine
Y = ['T', 'C'] #Pyrimidine
W = ['A', 'T']
S = ['G', 'C']
M = ['A', 'C']
K = ['G', 'T']
H = ['A', 'T', 'C']
B = ['G', 'C', 'T']
V = ['G', 'A', 'C']
D = ['G', 'A', 'T']
N = ['G', 'A', 'T', 'C']

SyntaxError: multiple statements found while compiling a single statement

R = ['A', 'G']
         
Y = ['T', 'C']
         
W = ['A', 'T']
         
S = ['G', 'C']
         
M = ['A', 'C']
         
K = ['G', 'T']
         
H = ['A', 'T', 'C']
         
B = ['G', 'C', 'T']
         
V = ['G', 'A', 'C']
         
D = ['G', 'A', 'T']
         
N = ['G', 'A', 'T', 'C']
         
bases = np.array(['R','Y','W','S','M','K','H','B','V','D','N'])
         
basesArray = [R, Y, W, S, M, K, H, B, V, D, N]
         
recogSiteCode = 'GTMKAC'
         
seq2modify = 'GTCGAC'
         
for i in bases:
    while i in recogSiteCode:
        baseIndex = np.where(bases==i)[0][0]
        bInRecogIdx = recogSite.find(i)
        for j in basesArray[baseIndex]:
            if j==seq2modify[bInRecogIdx]:
                recogSiteCode = recogSiteCode[:bInRecogIdx]+j+recogSiteCode[bInRecogIdx+1:]

                
Traceback (most recent call last):
  File "<pyshell#103>", line 4, in <module>
    bInRecogIdx = recogSite.find(i)
AttributeError: 'list' object has no attribute 'find'
recogSiteCode = "GTMKAC"
for i in bases:
    while i in recogSiteCode:
        baseIndex = np.where(bases==i)[0][0]
        bInRecogIdx = recogSiteCode.find(i)
        for j in basesArray[baseIndex]:
            if j==seq2modify[bInRecogIdx]:
                recogSiteCode = recogSiteCode[:bInRecogIdx]+j+recogSiteCode[bInRecogIdx+1:]

                
print(recogSiteCode)
GTCGAC
>>> recogSiteCode = 'GTMKKAC'
>>> seq2modify = 'GTCGTAC'
>>> for i in bases:
...     while i in recogSiteCode:
...         baseIndex = np.where(bases==i)[0][0]
...         bInRecogIdx = recogSiteCode.find(i)
...         for j in basesArray[baseIndex]:
...             if j==seq2modify[bInRecogIdx]:
...                 recogSiteCode = recogSiteCode[:bInRecogIdx]+j+recogSiteCode[bInRecogIdx+1:]
... 
...                 
>>> print(recogSiteCode)
GTCGTAC
>>> recogSiteCode.find('z')
-1
>>> len(basesArray)
11
>>> seq2modify[1:]
'TCGTAC'
>>> Gly = ["GGT", "GGC", "GGA", "GGG"]
>>> if "GGG" in Gly:
...     print("yes")
... 
...     
yes
>>> if "ggg" in Gly:
...     print("yes")
... else:
...     print("no")
... 
...     
no
>>> import RSModification as rs
Traceback (most recent call last):
  File "<pyshell#125>", line 1, in <module>
    import RSModification as rs
ModuleNotFoundError: No module named 'RSModification'
