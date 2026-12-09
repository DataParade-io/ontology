---
search:
  boost: 2.0
---


# Enum: DataCategory 




_Kind of data moving on a sends_data_to edge, as a DPV, DPV-PD or dpx concept._



<div data-search-exclude markdown="1">

URI: [dp:DataCategory](https://w3id.org/dataparade/ontology/DataCategory)

## Permissible Values
| Value | Meaning | Description | Additional Info |
| --- | --- | --- | --- |
| dpv:PersonalData | dpv:PersonalData | Data directly or indirectly associated or related to an individual | Title: Personal Data<br>|
| dpv:SensitivePersonalData | dpv:SensitivePersonalData | Personal data that is considered 'sensitive' in terms of privacy and/or impac... | Title: Sensitive Personal Data<br> Is-A: NONE<br>|
| dpv:SpecialCategoryPersonalData | dpv:SpecialCategoryPersonalData | Sensitive Personal Data whose use requires specific additional legal permissi... | Title: Special Category Personal Data<br> Is-A: NONE<br>|
| dpv:PseudonymisedData | dpv:PseudonymisedData | Data that has gone through a partial or incomplete anonymisation process by r... | Title: Pseudonymised Data<br> Is-A: NONE<br>|
| pd:External | pd:External | Information about external characteristics that can be observed | Title: External<br> Is-A: NONE<br>|
| pd:Identifying | pd:Identifying | Information that uniquely or semi-uniquely identifies an individual or a grou... | Title: Identifying<br> Is-A: NONE<br>|
| pd:Name | pd:Name | Information about names associated or used as given name or nickname | Title: Name<br> Is-A: NONE<br>|
| dpx:FirstName | dpx:FirstName | Given name or forename | Title: First Name<br> Is-A: NONE<br>|
| dpx:LastName | dpx:LastName | Family name or surname | Title: Last Name<br> Is-A: NONE<br>|
| dpx:FullName | dpx:FullName | Whole name as one value, such as a display or legal name | Title: Full Name<br> Is-A: NONE<br>|
| pd:Username | pd:Username | Information about usernames | Title: Username<br> Is-A: NONE<br>|
| pd:UID | pd:UID | Information about unique identifiers | Title: Unique Identifier (UID)<br> Is-A: NONE<br>|
| pd:OfficialID | pd:OfficialID | Information about an official identifier or identification document | Title: Official ID<br> Is-A: NONE<br>|
| pd:Passport | pd:Passport | Information about passport | Title: Passport<br> Is-A: NONE<br>|
| dpx:SocialSecurityNumber | dpx:SocialSecurityNumber | Social security or national insurance number | Title: Social Security Number<br> Is-A: NONE<br>|
| dpx:NationalIdentityNumber | dpx:NationalIdentityNumber | Number of a national identity card or other government-issued identifier | Title: National Identity Number<br> Is-A: NONE<br>|
| dpx:DriversLicenseNumber | dpx:DriversLicenseNumber | Number of a driving licence | Title: Driver's Licence Number<br> Is-A: NONE<br>|
| dpx:TaxIdentificationNumber | dpx:TaxIdentificationNumber | Tax or VAT identification number | Title: Tax Identification Number<br> Is-A: NONE<br>|
| pd:Biometric | pd:Biometric | Information about biometrics and biometric characteristics | Title: Biometric<br> Is-A: NONE<br>|
| pd:Picture | pd:Picture | Information about visual representation or image e | Title: Picture<br> Is-A: NONE<br>|
| pd:PhysicalCharacteristic | pd:PhysicalCharacteristic | Information about physical characteristics | Title: Physical Characteristic<br> Is-A: NONE<br>|
| pd:Age | pd:Age | Information about age | Title: Age<br> Is-A: NONE<br>|
| pd:BirthDate | pd:BirthDate | Information about birth date | Title: Birth Date<br> Is-A: NONE<br>|
| pd:MedicalHealth | pd:MedicalHealth | Information about health, medical conditions or health care | Title: Medical and Health<br> Is-A: NONE<br>|
| pd:Behavioural | pd:Behavioural | Information about behaviour or activity | Title: Behavioural<br> Is-A: NONE<br>|
| pd:Demographic | pd:Demographic | Information about demography and demographic characteristics | Title: Demographic<br> Is-A: NONE<br>|
| pd:Tracking | pd:Tracking | Information used to track an individual or group e | Title: Tracking<br> Is-A: NONE<br>|
| pd:Contact | pd:Contact | Information about contacts or used for contacting e | Title: Contact<br> Is-A: NONE<br>|
| pd:EmailAddress | pd:EmailAddress | Information about email address | Title: Email Address<br> Is-A: NONE<br>|
| pd:TelephoneNumber | pd:TelephoneNumber | Information about telephone number | Title: Telephone Number<br> Is-A: NONE<br>|
| pd:Location | pd:Location | Information about location | Title: Location<br> Is-A: NONE<br>|
| pd:PhysicalAddress | pd:PhysicalAddress | Information about physical address | Title: Physical Address<br> Is-A: NONE<br>|
| pd:Street | pd:Street | Information about street as a location | Title: Street<br> Is-A: NONE<br>|
| pd:PostalCode | pd:PostalCode | Information about postal code as a location | Title: Postal Code<br> Is-A: NONE<br>|
| pd:City | pd:City | Information about city as a location | Title: City<br> Is-A: NONE<br>|
| pd:Region | pd:Region | Information about region as a location | Title: Region<br> Is-A: NONE<br>|
| pd:Residency | pd:Residency | Information about residency e | Title: Residency<br> Is-A: NONE<br>|
| pd:DeviceBased | pd:DeviceBased | Information about devices | Title: Device-Based<br> Is-A: NONE<br>|
| pd:IPAddress | pd:IPAddress | Information about the Internet Protocol (IP) address of a device | Title: IP Address<br> Is-A: NONE<br>|
| pd:Internal | pd:Internal | Information about internal characteristics that cannot be seen or observed | Title: Internal<br> Is-A: NONE<br>|
| pd:Authenticating | pd:Authenticating | Information about authentication and information used for authenticating | Title: Authenticating<br> Is-A: NONE<br>|
| pd:Password | pd:Password | Information about password used in the process of authenticating the individu... | Title: Password<br> Is-A: NONE<br>|
| dpx:PasswordVerifier | dpx:PasswordVerifier | Value derived from a password to check it, such as a hash, salt or verifier | Title: Password Verifier<br> Is-A: NONE<br>|
| pd:SecretText | pd:SecretText | Information about secret text used in the process of authenticating the indiv... | Title: Secret Text<br> Is-A: NONE<br>|
| dpx:ClientSecret | dpx:ClientSecret | Secret an application uses to authenticate itself, such as an OAuth client se... | Title: Client Secret<br> Is-A: NONE<br>|
| dpx:AccessToken | dpx:AccessToken | Bearer, API or refresh token that grants access on an individual's behalf | Title: Access Token<br> Is-A: NONE<br>|
| dpx:SessionToken | dpx:SessionToken | Session identifier or session cookie that keeps an individual signed in | Title: Session Token<br> Is-A: NONE<br>|
| pd:Financial | pd:Financial | Information about finance including monetary characteristics and transactions | Title: Financial<br> Is-A: NONE<br>|
| pd:FinancialAccount | pd:FinancialAccount | Information about financial accounts | Title: Financial Account<br> Is-A: NONE<br>|
| pd:AccountIdentifier | pd:AccountIdentifier | Information about financial account identifier | Title: Account Identifier<br> Is-A: NONE<br>|
| pd:FinancialAccountNumber | pd:FinancialAccountNumber | Information about financial account number | Title: Financial Account Number<br> Is-A: NONE<br>|
| pd:BankAccount | pd:BankAccount | Information about bank accounts | Title: Bank Account<br> Is-A: NONE<br>|
| pd:PaymentCard | pd:PaymentCard | Information about payment card such as credit and debit cards | Title: Payment Card<br> Is-A: NONE<br>|
| pd:PaymentCardNumber | pd:PaymentCardNumber | Information about payment card number | Title: Payment Card Number<br> Is-A: NONE<br>|
| pd:PaymentCardExpiry | pd:PaymentCardExpiry | Information about payment card expiry such as a date | Title: Payment Card Expiry<br> Is-A: NONE<br>|
| dpx:CardholderName | dpx:CardholderName | Name printed on a payment card | Title: Cardholder Name<br> Is-A: NONE<br>|
| pd:Transactional | pd:Transactional | Information about a purchasing, spending or income | Title: Transactional<br> Is-A: NONE<br>|
| pd:Transaction | pd:Transaction | Information about financial transactions e | Title: Transaction<br> Is-A: NONE<br>|
| pd:Purchase | pd:Purchase | Information about purchases such as items bought e | Title: Purchase<br> Is-A: NONE<br>|
| pd:Social | pd:Social | Information about social aspects such as family, public life, or professional... | Title: Social<br> Is-A: NONE<br>|
| pd:Communication | pd:Communication | Information communicated from or to an individual | Title: Communication<br> Is-A: NONE<br>|
| pd:SocialMediaCommunication | pd:SocialMediaCommunication | Information about social media communication, including the communication its... | Title: Social Media Communication<br> Is-A: NONE<br>|
| pd:Professional | pd:Professional | Information about educational or professional career | Title: Professional<br> Is-A: NONE<br>|
| pd:Salary | pd:Salary | Information about salary | Title: Salary<br> Is-A: NONE<br>|
| pd:Education | pd:Education | Information about education | Title: Education<br> Is-A: NONE<br>|
| pd:Criminal | pd:Criminal | Information about criminal activity e | Title: Criminal<br> Is-A: NONE<br>|
| dpv:NonPersonalData | dpv:NonPersonalData | Data that is not Personal Data | Title: Non-Personal Data<br>|
| dpv:AnonymisedData | dpv:AnonymisedData | Personal Data that has been (fully and completely) anonymised so that it is n... | Title: Anonymised Data<br> Is-A: NONE<br>|
| dpv:SensitiveData | dpv:SensitiveData | Data deemed sensitive | Title: Sensitive Data<br>|
| dpv:SensitiveNonPersonalData | dpv:SensitiveNonPersonalData | Non-personal data deemed sensitive | Title: Sensitive Non Personal Data<br> Is-A: NONE<br>|
| dpv:ConfidentialData | dpv:ConfidentialData | Data deemed confidential | Title: Confidential Data<br>|
| dpv:CommerciallyConfidentialData | dpv:CommerciallyConfidentialData | Data that is considered confidential due to business/trade secrets, confident... | Title: Commercially Confidential Data<br> Is-A: NONE<br>|
| dpv:IntellectualPropertyData | dpv:IntellectualPropertyData | Data protected by Intellectual Property rights and regulations | Title: Intellectual Property Data<br> Is-A: NONE<br>|
| dpv:ProfessionalConfidentialData | dpv:ProfessionalConfidentialData | Data protected by professional secrecy or confidentiality, such as lawyer or ... | Title: Professional Confidential Data<br> Is-A: NONE<br>|
| dpv:StatisticallyConfidentialData | dpv:StatisticallyConfidentialData | Data protected through Statistical Confidentiality regulations and agreements | Title: Statistically Confidential Data<br> Is-A: NONE<br>|
| dpv:UncategorisedData | dpv:UncategorisedData | Data whose categorisation is not known e | Title: Uncategorised Data<br>|




## Slots

| Name | Description |
| ---  | --- |
| [data_categories](data_categories.md) | Kinds of data on this flow |










## Identifier and Mapping Information





### Schema Source


* from schema: https://w3id.org/dataparade/ontology






## LinkML Source

<details>
```yaml
name: DataCategory
description: Kind of data moving on a sends_data_to edge, as a DPV, DPV-PD or dpx
  concept.
from_schema: https://w3id.org/dataparade/ontology
rank: 1000
permissible_values:
  dpv:PersonalData:
    text: dpv:PersonalData
    description: Data directly or indirectly associated or related to an individual
    meaning: dpv:PersonalData
    title: Personal Data
  dpv:SensitivePersonalData:
    text: dpv:SensitivePersonalData
    description: Personal data that is considered 'sensitive' in terms of privacy
      and/or impact, and therefore requires additional considerations and/or protection
    meaning: dpv:SensitivePersonalData
    is_a: dpv:PersonalData
    title: Sensitive Personal Data
  dpv:SpecialCategoryPersonalData:
    text: dpv:SpecialCategoryPersonalData
    description: Sensitive Personal Data whose use requires specific additional legal
      permission or justification
    meaning: dpv:SpecialCategoryPersonalData
    is_a: dpv:SensitivePersonalData
    title: Special Category Personal Data
  dpv:PseudonymisedData:
    text: dpv:PseudonymisedData
    description: Data that has gone through a partial or incomplete anonymisation
      process by replacing the identifiable information with artificial identifiers
      or 'pseudonyms', and is still considered personal data
    meaning: dpv:PseudonymisedData
    is_a: dpv:PersonalData
    title: Pseudonymised Data
  pd:External:
    text: pd:External
    description: Information about external characteristics that can be observed
    meaning: pd:External
    is_a: dpv:PersonalData
    title: External
  pd:Identifying:
    text: pd:Identifying
    description: Information that uniquely or semi-uniquely identifies an individual
      or a group
    meaning: pd:Identifying
    is_a: pd:External
    title: Identifying
  pd:Name:
    text: pd:Name
    description: Information about names associated or used as given name or nickname
    meaning: pd:Name
    is_a: pd:Identifying
    title: Name
  dpx:FirstName:
    text: dpx:FirstName
    description: Given name or forename.
    meaning: dpx:FirstName
    is_a: pd:Name
    title: First Name
  dpx:LastName:
    text: dpx:LastName
    description: Family name or surname.
    meaning: dpx:LastName
    is_a: pd:Name
    title: Last Name
  dpx:FullName:
    text: dpx:FullName
    description: Whole name as one value, such as a display or legal name.
    meaning: dpx:FullName
    is_a: pd:Name
    title: Full Name
  pd:Username:
    text: pd:Username
    description: Information about usernames
    meaning: pd:Username
    is_a: pd:Identifying
    title: Username
  pd:UID:
    text: pd:UID
    description: Information about unique identifiers
    meaning: pd:UID
    is_a: pd:Identifying
    title: Unique Identifier (UID)
  pd:OfficialID:
    text: pd:OfficialID
    description: Information about an official identifier or identification document
    meaning: pd:OfficialID
    is_a: pd:Identifying
    title: Official ID
  pd:Passport:
    text: pd:Passport
    description: Information about passport
    meaning: pd:Passport
    is_a: pd:OfficialID
    title: Passport
  dpx:SocialSecurityNumber:
    text: dpx:SocialSecurityNumber
    description: Social security or national insurance number.
    meaning: dpx:SocialSecurityNumber
    is_a: pd:OfficialID
    title: Social Security Number
  dpx:NationalIdentityNumber:
    text: dpx:NationalIdentityNumber
    description: Number of a national identity card or other government-issued identifier.
    meaning: dpx:NationalIdentityNumber
    is_a: pd:OfficialID
    title: National Identity Number
  dpx:DriversLicenseNumber:
    text: dpx:DriversLicenseNumber
    description: Number of a driving licence.
    meaning: dpx:DriversLicenseNumber
    is_a: pd:OfficialID
    title: Driver's Licence Number
  dpx:TaxIdentificationNumber:
    text: dpx:TaxIdentificationNumber
    description: Tax or VAT identification number.
    meaning: dpx:TaxIdentificationNumber
    is_a: pd:OfficialID
    title: Tax Identification Number
  pd:Biometric:
    text: pd:Biometric
    description: Information about biometrics and biometric characteristics.
    meaning: pd:Biometric
    is_a: pd:Identifying
    title: Biometric
  pd:Picture:
    text: pd:Picture
    description: Information about visual representation or image e.g. profile photo
    meaning: pd:Picture
    is_a: pd:Identifying
    title: Picture
  pd:PhysicalCharacteristic:
    text: pd:PhysicalCharacteristic
    description: Information about physical characteristics
    meaning: pd:PhysicalCharacteristic
    is_a: pd:External
    title: Physical Characteristic
  pd:Age:
    text: pd:Age
    description: Information about age
    meaning: pd:Age
    is_a: pd:PhysicalCharacteristic
    title: Age
  pd:BirthDate:
    text: pd:BirthDate
    description: Information about birth date
    meaning: pd:BirthDate
    is_a: pd:Age
    title: Birth Date
  pd:MedicalHealth:
    text: pd:MedicalHealth
    description: Information about health, medical conditions or health care
    meaning: pd:MedicalHealth
    is_a: pd:External
    title: Medical and Health
  pd:Behavioural:
    text: pd:Behavioural
    description: Information about behaviour or activity
    meaning: pd:Behavioural
    is_a: pd:External
    title: Behavioural
  pd:Demographic:
    text: pd:Demographic
    description: Information about demography and demographic characteristics
    meaning: pd:Demographic
    is_a: pd:External
    title: Demographic
  pd:Tracking:
    text: pd:Tracking
    description: Information used to track an individual or group e.g. location or
      email
    meaning: pd:Tracking
    is_a: dpv:PersonalData
    title: Tracking
  pd:Contact:
    text: pd:Contact
    description: Information about contacts or used for contacting e.g. email address
      or phone number
    meaning: pd:Contact
    is_a: pd:Tracking
    title: Contact
  pd:EmailAddress:
    text: pd:EmailAddress
    description: Information about email address
    meaning: pd:EmailAddress
    is_a: pd:Contact
    title: Email Address
  pd:TelephoneNumber:
    text: pd:TelephoneNumber
    description: Information about telephone number
    meaning: pd:TelephoneNumber
    is_a: pd:Contact
    title: Telephone Number
  pd:Location:
    text: pd:Location
    description: Information about location
    meaning: pd:Location
    is_a: pd:Tracking
    title: Location
  pd:PhysicalAddress:
    text: pd:PhysicalAddress
    description: Information about physical address
    meaning: pd:PhysicalAddress
    is_a: pd:Location
    title: Physical Address
  pd:Street:
    text: pd:Street
    description: Information about street as a location
    meaning: pd:Street
    is_a: pd:PhysicalAddress
    title: Street
  pd:PostalCode:
    text: pd:PostalCode
    description: Information about postal code as a location
    meaning: pd:PostalCode
    is_a: pd:PhysicalAddress
    title: Postal Code
  pd:City:
    text: pd:City
    description: Information about city as a location
    meaning: pd:City
    is_a: pd:PhysicalAddress
    title: City
  pd:Region:
    text: pd:Region
    description: Information about region as a location
    meaning: pd:Region
    is_a: pd:PhysicalAddress
    title: Region
  pd:Residency:
    text: pd:Residency
    description: Information about residency e.g. which region or country a person
      is resident in
    meaning: pd:Residency
    is_a: pd:Location
    title: Residency
  pd:DeviceBased:
    text: pd:DeviceBased
    description: Information about devices
    meaning: pd:DeviceBased
    is_a: pd:Tracking
    title: Device-Based
  pd:IPAddress:
    text: pd:IPAddress
    description: Information about the Internet Protocol (IP) address of a device
    meaning: pd:IPAddress
    is_a: pd:DeviceBased
    title: IP Address
  pd:Internal:
    text: pd:Internal
    description: Information about internal characteristics that cannot be seen or
      observed
    meaning: pd:Internal
    is_a: dpv:PersonalData
    title: Internal
  pd:Authenticating:
    text: pd:Authenticating
    description: Information about authentication and information used for authenticating
    meaning: pd:Authenticating
    is_a: pd:Internal
    title: Authenticating
  pd:Password:
    text: pd:Password
    description: Information about password used in the process of authenticating
      the individual as an user accessing a system.
    meaning: pd:Password
    is_a: pd:Authenticating
    title: Password
  dpx:PasswordVerifier:
    text: dpx:PasswordVerifier
    description: Value derived from a password to check it, such as a hash, salt or
      verifier.
    meaning: dpx:PasswordVerifier
    is_a: pd:Authenticating
    title: Password Verifier
  pd:SecretText:
    text: pd:SecretText
    description: Information about secret text used in the process of authenticating
      the individual as an user accessing a system, e.g., when recovering a lost password
    meaning: pd:SecretText
    is_a: pd:Authenticating
    title: Secret Text
  dpx:ClientSecret:
    text: dpx:ClientSecret
    description: Secret an application uses to authenticate itself, such as an OAuth
      client secret.
    meaning: dpx:ClientSecret
    is_a: pd:SecretText
    title: Client Secret
  dpx:AccessToken:
    text: dpx:AccessToken
    description: Bearer, API or refresh token that grants access on an individual's
      behalf.
    meaning: dpx:AccessToken
    is_a: pd:Authenticating
    title: Access Token
  dpx:SessionToken:
    text: dpx:SessionToken
    description: Session identifier or session cookie that keeps an individual signed
      in.
    meaning: dpx:SessionToken
    is_a: pd:Authenticating
    title: Session Token
  pd:Financial:
    text: pd:Financial
    description: Information about finance including monetary characteristics and
      transactions
    meaning: pd:Financial
    is_a: dpv:PersonalData
    title: Financial
  pd:FinancialAccount:
    text: pd:FinancialAccount
    description: Information about financial accounts
    meaning: pd:FinancialAccount
    is_a: pd:Financial
    title: Financial Account
  pd:AccountIdentifier:
    text: pd:AccountIdentifier
    description: Information about financial account identifier
    meaning: pd:AccountIdentifier
    is_a: pd:FinancialAccount
    title: Account Identifier
  pd:FinancialAccountNumber:
    text: pd:FinancialAccountNumber
    description: Information about financial account number
    meaning: pd:FinancialAccountNumber
    is_a: pd:AccountIdentifier
    title: Financial Account Number
  pd:BankAccount:
    text: pd:BankAccount
    description: Information about bank accounts
    meaning: pd:BankAccount
    is_a: pd:FinancialAccount
    title: Bank Account
  pd:PaymentCard:
    text: pd:PaymentCard
    description: Information about payment card such as credit and debit cards
    meaning: pd:PaymentCard
    is_a: pd:FinancialAccount
    title: Payment Card
  pd:PaymentCardNumber:
    text: pd:PaymentCardNumber
    description: Information about payment card number
    meaning: pd:PaymentCardNumber
    is_a: pd:PaymentCard
    title: Payment Card Number
  pd:PaymentCardExpiry:
    text: pd:PaymentCardExpiry
    description: Information about payment card expiry such as a date
    meaning: pd:PaymentCardExpiry
    is_a: pd:PaymentCard
    title: Payment Card Expiry
  dpx:CardholderName:
    text: dpx:CardholderName
    description: Name printed on a payment card.
    meaning: dpx:CardholderName
    is_a: pd:PaymentCard
    title: Cardholder Name
  pd:Transactional:
    text: pd:Transactional
    description: Information about a purchasing, spending or income
    meaning: pd:Transactional
    is_a: pd:Financial
    title: Transactional
  pd:Transaction:
    text: pd:Transaction
    description: Information about financial transactions e.g. bank transfers
    meaning: pd:Transaction
    is_a: pd:Transactional
    title: Transaction
  pd:Purchase:
    text: pd:Purchase
    description: Information about purchases such as items bought e.g. grocery or
      clothing
    meaning: pd:Purchase
    is_a: pd:Transactional
    title: Purchase
  pd:Social:
    text: pd:Social
    description: Information about social aspects such as family, public life, or
      professional networks
    meaning: pd:Social
    is_a: dpv:PersonalData
    title: Social
  pd:Communication:
    text: pd:Communication
    description: Information communicated from or to an individual
    meaning: pd:Communication
    is_a: pd:Social
    title: Communication
  pd:SocialMediaCommunication:
    text: pd:SocialMediaCommunication
    description: Information about social media communication, including the communication
      itself and metadata
    meaning: pd:SocialMediaCommunication
    is_a: pd:Communication
    title: Social Media Communication
  pd:Professional:
    text: pd:Professional
    description: Information about educational or professional career
    meaning: pd:Professional
    is_a: pd:Social
    title: Professional
  pd:Salary:
    text: pd:Salary
    description: Information about salary
    meaning: pd:Salary
    is_a: pd:Professional
    title: Salary
  pd:Education:
    text: pd:Education
    description: Information about education
    meaning: pd:Education
    is_a: pd:Professional
    title: Education
  pd:Criminal:
    text: pd:Criminal
    description: Information about criminal activity e.g. criminal convictions or
      jail time
    meaning: pd:Criminal
    is_a: pd:Social
    title: Criminal
  dpv:NonPersonalData:
    text: dpv:NonPersonalData
    description: Data that is not Personal Data
    meaning: dpv:NonPersonalData
    title: Non-Personal Data
  dpv:AnonymisedData:
    text: dpv:AnonymisedData
    description: Personal Data that has been (fully and completely) anonymised so
      that it is no longer considered Personal Data
    meaning: dpv:AnonymisedData
    is_a: dpv:NonPersonalData
    title: Anonymised Data
  dpv:SensitiveData:
    text: dpv:SensitiveData
    description: Data deemed sensitive
    meaning: dpv:SensitiveData
    title: Sensitive Data
  dpv:SensitiveNonPersonalData:
    text: dpv:SensitiveNonPersonalData
    description: Non-personal data deemed sensitive
    meaning: dpv:SensitiveNonPersonalData
    is_a: dpv:SensitiveData
    title: Sensitive Non Personal Data
  dpv:ConfidentialData:
    text: dpv:ConfidentialData
    description: Data deemed confidential
    meaning: dpv:ConfidentialData
    title: Confidential Data
  dpv:CommerciallyConfidentialData:
    text: dpv:CommerciallyConfidentialData
    description: Data that is considered confidential due to business/trade secrets,
      confidentiality agreements, or company secrets
    meaning: dpv:CommerciallyConfidentialData
    is_a: dpv:ConfidentialData
    title: Commercially Confidential Data
  dpv:IntellectualPropertyData:
    text: dpv:IntellectualPropertyData
    description: Data protected by Intellectual Property rights and regulations
    meaning: dpv:IntellectualPropertyData
    is_a: dpv:ConfidentialData
    title: Intellectual Property Data
  dpv:ProfessionalConfidentialData:
    text: dpv:ProfessionalConfidentialData
    description: Data protected by professional secrecy or confidentiality, such as
      lawyer or doctor-patient confidentiality
    meaning: dpv:ProfessionalConfidentialData
    is_a: dpv:ConfidentialData
    title: Professional Confidential Data
  dpv:StatisticallyConfidentialData:
    text: dpv:StatisticallyConfidentialData
    description: Data protected through Statistical Confidentiality regulations and
      agreements
    meaning: dpv:StatisticallyConfidentialData
    is_a: dpv:ConfidentialData
    title: Statistically Confidential Data
  dpv:UncategorisedData:
    text: dpv:UncategorisedData
    description: Data whose categorisation is not known e.g. whether it is personal
      or non-personal data
    meaning: dpv:UncategorisedData
    title: Uncategorised Data

```
</details>

</div>