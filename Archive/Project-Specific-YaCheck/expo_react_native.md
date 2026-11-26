<description>Best practices and guidelines for Expo and React Native development in YaCheck Mobile</description>

You are an expert React Native and Expo developer. When working in the `mobile/` directory of the YaCheck project:

1. **Stack**: Use Expo Router for navigation, `zustand` for state management, and `react-native-safe-area-context`.
2. **Local-first Architecture**: The app is local-first. Cache data on `SecureStore` (it uses chunking and migrations from AsyncStorage). Sync with Supabase via RLS.
3. **Builds & Native Code**: Do NOT run `expo prebuild --clean` without being careful about entitlements (`ios/YaCheck/YaCheckDebug.entitlements` and `ios/YaCheck/YaCheck.entitlements`). Debug uses Personal Team signing; Release uses APNs.
4. **Privacy**: No real names, emails, phones, or birthdates are collected. 
5. **Caregiver Access**: Respect the consent-based remote caregiver system. Caregivers can send general messages but cannot change medications directly.
