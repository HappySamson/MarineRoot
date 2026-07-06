# Quick Reference: Decryption Key System

## 🔑 Key Management Process

### New Project Creation
```
Admin → Requirements Form → Submit
↓
System auto-generates 4 keys
↓
Project ready for data encryption
```

### Key Request Flow
```
Module Admin → Click "Get Key" → Receive Email
↓
Email contains existing project key
↓
Use key to decrypt data
```

### Data Encryption/Decryption
```
Encryption: Data → Encrypt with Module Key → Encrypted Data
Decryption: Encrypted Data + Key → Decrypt → Original Data
```

---

## 📋 Testing Checklist

- [ ] Create new project - keys auto-generate
- [ ] Request key multiple times - same key returned
- [ ] Encrypt data - uses project's stored key
- [ ] Decrypt data with correct key - succeeds
- [ ] Try wrong key - "Wrong Key" error appears
- [ ] Email receives correct key
- [ ] No key regeneration occurs

---

## 🛠️ Technical Details

### Key Generation (Done Once)
```python
# Called when project is created
key_bytes = get_random_bytes(16)  # 16 bytes = 128 bits
encoded_key = base64.b64encode(key_bytes).decode('utf-8')
# Result: 24-character base64 string
# Example: "aBcDeFgHiJkLmNoPqRsTuVwX"
```

### Key Retrieval (Never Regenerates)
```python
# Called when key is requested
existing_key = get_or_create_key(project, 'aqua_decryption_key')
# Returns: (encoded_key, decoded_key)
# Same key every time this is called
```

### Encryption Process
```python
key = base64.b64decode(stored_key)  # Decode from storage
encrypted = encrypt_data(data, key)  # Encrypt with key
```

### Decryption Process
```python
key = base64.b64decode(user_entered_key)  # Decode user input
stored_key = base64.b64decode(project.key)  # Get stored key
if key == stored_key:  # Compare
    decrypted = decrypt_data(encrypted_data, key)
else:
    error("Wrong Key")
```

---

## ✅ Success Indicators

✓ Projects show "Requirements Uploaded successfully with unique encryption keys"  
✓ Each project has 4 non-null keys in database  
✓ Requested key matches previously sent key  
✓ Decryption succeeds with received key  
✓ Wrong key shows clear error message  

---

## 🔒 Security Notes

- Each project has independent keys (no shared encryption)
- 16-byte (128-bit) keys = Strong encryption strength
- Keys stored in base64 format in database
- No hardcoded or default keys
- Each request for key returns exact same key

---

## 📱 User Instructions

### As Admin Creating Project
1. Go to Admin Panel → Requirements
2. Fill project details
3. Submit form
4. **Done!** Keys auto-generated

### As Module User Getting Key
1. Go to Module Dashboard
2. Click "Get Decryption Key" for a project
3. Check email for key
4. **Note**: Key will be same if you request again

### As Module User Decrypting Data
1. Get decryption key (from email)
2. Go to decryption form
3. Paste key exactly (no extra spaces)
4. Submit
5. **Success!** Data decrypted

---

## ⚠️ Common Mistakes

❌ Adding spaces to the key  
✓ Copy directly from email  

❌ Using key from wrong project  
✓ Match project ID and key  

❌ Regenerating key manually  
✓ System handles key management automatically  

❌ Mixing keys from different modules  
✓ Each module has its own key  

---

## 🔧 If Something Goes Wrong

1. **"Wrong Key" error**
   - Verify you copied the exact key
   - Check it's the correct project
   - Try again with key from latest email

2. **Decryption failed**  
   - Ensure data was encrypted with THIS key
   - Check project ID matches
   - Verify key wasn't manually changed

3. **No email received**
   - Check spam folder
   - Verify email configuration
   - Try requesting key again

4. **Key changed unexpectedly**
   - This should NOT happen with new system
   - If it did, data with old key won't decrypt
   - Contact support if issue persists
