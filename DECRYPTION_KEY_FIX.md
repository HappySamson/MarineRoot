# Decryption Key Fix - Complete Documentation

## Problem Statement
When receiving a decryption key, the system was showing "not correct" or decryption was failing. This was caused by the system generating a **new random key each time** a key was requested, overwriting the original key used to encrypt the data.

### Root Cause
- **Before**: `getkey_aqua()`, `getkey_stress()`, `getkey_bio()`, and `getkey_eco()` functions generated fresh random keys every time they were called
- **Result**: Data encrypted with KEY1 would be attempted to decrypt with KEY2 or KEY3, causing validation failure
- **Error Message**: "Wrong Key, Kindly enter the correct key to continue."

---

## Solution Overview
The fix ensures that **each project gets unique, persistent encryption keys** that are generated once and reused consistently.

### Key Changes

#### 1. **New Helper Functions in `ad_min/utils.py`**
```python
def generate_project_key()
  → Generates a 16-byte cryptographic key using secure random bytes

def encode_key(key_bytes)
  → Converts raw bytes to base64 string for database storage

def decode_key(encoded_key)
  → Converts base64 string back to bytes for encryption/decryption

def get_or_create_key(hydra_object, key_field)
  → Smart function that:
    ✓ Retrieves existing key if present
    ✓ Generates new key only if none exists
    ✓ Returns both encoded (string) and decoded (bytes) formats
```

#### 2. **Updated Key Request Functions**
All modules now use `get_or_create_key()` instead of generating fresh keys:

| Module | Function | Before | After |
|--------|----------|--------|-------|
| AquaForge | `getkey_aqua()` | Generated new key | Retrieves existing key |
| StressEval | `getkey_stress()` | Generated new key | Retrieves existing key |
| BioMonitor | `getkey_bio()` | Generated new key | Retrieves existing key |
| EcoReport | `getkey_eco()` | Generated new key | Retrieves existing key |

#### 3. **Enhanced Project Creation**
When a new project is created in the admin panel via `requirements()` function:
- ✅ 4 unique cryptographic keys are generated (one per module)
- ✅ Keys are saved immediately with the project
- ✅ Users never see uninitialized keys

### Project Key Generation Flow
```
New Project Created
    ↓
Generate 4 unique keys:
  • aqua_decryption_key
  • stress_decryption_key  
  • bio_decryption_key
  • eco_decryption_key
    ↓
Save all keys with project
    ↓
Keys available for data encryption
```

---

## How It Works Now

### 1. **Creating a New Project**
Admin creates a project with material type, box size, etc.
```
System Action:
  1. Generates Project:1
  2. Generates 4 keys (one per module)
  3. Saves project with all keys
  4. Success message: "Requirements Uploaded successfully with unique encryption keys"
```

### 2. **Encrypting Data**
When module encrypts data:
```
System Action:
  1. Retrieves project
  2. Gets stored decryption key
  3. Encrypts data using that key
  4. Stores encrypted data and key reference
```

### 3. **Requesting Decryption Key**
User clicks "Get Key" for a module:
```
System Action:
  1. Retrieves project
  2. Calls get_or_create_key() with the key field
  3. Returns EXISTING key (no new one generated)
  4. Sends key via email
  5. Message: "Decryption Key sent successfully"
```

### 4. **Decrypting Data**
User enters received key to decrypt:
```
System Action:
  1. User enters key
  2. System compares with stored key
  3. If MATCH: Decrypt data ✓
  4. If NO MATCH: Show "Wrong Key" error ✗
  5. No key regeneration happens during decryption
```

---

## Key Files Modified

### Core Files
1. **`ad_min/utils.py`**
   - Added key generation helper functions
   - New: `generate_project_key()`, `encode_key()`, `decode_key()`, `get_or_create_key()`

2. **`ad_min/views.py`**
   - Enhanced `requirements()` to generate 4 keys per project
   - Added imports for key generation functions

### Module Views (Each Updated Identically)
3. **`aquaforge/views.py`**
   - Updated `getkey_aqua()` to use `get_or_create_key()`
   - Added imports

4. **`stresseval/views.py`**
   - Updated `getkey_stress()` to use `get_or_create_key()`
   - Added imports

5. **`bio_monitor/views.py`**
   - Updated `getkey_bio()` to use `get_or_create_key()`
   - Added imports

6. **`eco_report/views.py`**
   - Updated `getkey_eco()` to use `get_or_create_key()`
   - Added imports

---

## Verification & Testing

### ✅ Test 1: New Project Creation
1. Go to Admin Panel → Requirements
2. Fill in project details
3. Submit form
4. ✓ **Expected**: "Requirements Uploaded successfully with unique encryption keys"

### ✅ Test 2: Key Consistency  
1. Create new project
2. Request key for Module 1 (e.g., AquaForge) → Get KEY_A
3. Request key again → Should get **same KEY_A** (not a different key)
4. ✓ **Expected**: Same key both times

### ✅ Test 3: Encryption & Decryption
1. Admin encrypts data for a project
2. Get the decryption key
3. Use that key to decrypt
4. ✓ **Expected**: "Decryption Successful"

### ✅ Test 4: Wrong Key Handling
1. Request correct key for a project
2. Try decrypting with a wrong key
3. ✓ **Expected**: "Wrong Key, Kindly enter the correct key to continue."

---

## Database Impact

### No Migration Required
- Existing `aqua_decryption_key`, `stress_decryption_key`, `bio_decryption_key`, and `eco_decryption_key` fields unchanged
- Existing projects continue to work
- New projects get keys on creation

### Data Integrity
- No data loss
- Existing encrypted data remains valid
- Keys stored in same format as before (base64 encoded)

---

## Security Benefits

1. **Unique Keys Per Project** - Each project has independent encryption keys
2. **Key Persistence** - Keys never change accidentally
3. **Deterministic Behavior** - Same key always used for same project
4. **No Key Regeneration** - Prevents accidental key overwrites
5. **Early Generation** - Keys available from project creation

---

## Troubleshooting

### Issue: "Decryption error: Decrypted data is not valid"
**Cause**: Key mismatch (old data encrypted with different key)
**Solution**: 
- Verify you're using the correct key
- Check project ID is correct
- If data was encrypted before this fix, it needs the original key

### Issue: "Wrong Key" message after entering correct key
**Cause**: Key encoding/decoding mismatch
**Solution**:
- Ensure no extra spaces in the key
- Copy key directly from email
- Check email for correct key transmission

### Issue: Email not sent with key
**Cause**: Email configuration issue
**Solution**:
- Check Django email settings in `settings.py`
- Verify SMTP credentials
- Check logs for email errors

---

## Deployment Notes

### ✅ After Deployment
1. No database migration needed
2. No data cleanup required
3. All existing projects continue to work
4. New projects get keys automatically
5. No admin action required

### ⚠️ Important
- This is a **non-breaking change**
- Old projects can still use their existing keys
- The system gracefully handles old projects

---

## Summary

| Aspect | Before | After |
|--------|--------|-------|
| Key Generation | Every request | Once per project |
| Key Consistency | ❌ Keys changed | ✅ Keys persist |
| Decryption Success | ❌ Frequent failures | ✅ Works reliably |
| Error Message | "not correct" | Clear diagnostics |
| New Projects | No keys | Keys pre-generated |

---

## Contact & Support
For decryption issues or questions about this fix, verify:
1. Project has encryption keys in database
2. Data was encrypted with the same module's key
3. Key encoding is correct (base64 format)
4. No special characters in copied key
