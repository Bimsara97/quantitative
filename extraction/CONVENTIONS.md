# Transcription conventions (for consistency across all 95)
Images: /tmp/claude-0/s/945788711196/scratchpad/scan/pNNN_P.jpg (P=1..9). Zoom: pdftoppm -r 130 -f/-l page -x -y -W -H on source PDF.
JSON per questionnaire in extraction/json/NNN.json; build: cd extraction && python3 build.py template.xlsx json OUT.xlsx
Keys: exact Main_Data var names, plus groups:
 q1112 = [Water,Electricity,DrinkWater,Toilet_Sewer,Drainage,Garbage,Lift,Stairs_Corridor,CommonLight,OpenSpace] (0-4)
 q21 = [BasicFac,Employment,Education,Health,SocialEnv,Security,Leisure,Freedom]
 q22 = {HomeIncome:[b,a],Community:[b,a],Guests:[b,a],ElderMobility:[b,a],Sport1:[name,b,a],Member1:[name,b,a],Other:[spec,b,a]}
 q313 = {InterestLoan,BankLoan,CreditCard,Maintenance,MgmtFee,Utility,Transport,EduExp:[b,a]; OtherDebt1/2,OtherExp1-3,Saving1/2:[name,b,a]}
 q337 = list of ticked codes (null if whole question blank)
 q341 = [Peaceful,Economic,NewOpp,Education,Rights,Citizen,Youth,Hope,FreeEnv]
 members = [mem_no,name,rel,age,eth,relig,sex,marital,disab,disab_spec,edu]  (respondent = mem 1, rel 1; others rel relative to respondent)
 income = [mem_no,name,nature,job,income]
Missing coded -> builder fills 99 automatically (leave out / null).
Coding choices: Q2.2 tick=1, cross/'නැත'=2; blank cell in a row with an answer elsewhere=2; whole row blank=99.
 Minors' marital '-' -> 1 unmarried; disability '-' -> 2. Education: OL->5, AL->6, grade 1-5->3, 6-10/'8 වසර'->4, nursery/pre-school->2, none->1, degree->8, diploma->7.
 Ethnicity words: සිංහල1 දෙමළ2 මුස්ලිම්4. Religion: බෞද්ධ1 හින්දු2 ඉස්ලාම්3 කතෝලික4 ක්‍රිස්තියානි5.
 Income nature: daily/casual/temporary->5, private->3, self-employed/business->4, govt->1, foreign->6, pension->7.
 Free-text: write respondent's words in Sinhala as written; English as written. Ambiguities -> Remarks.
- Unnamed sport/membership rows -> name '(නම සඳහන් කර නැත)'
