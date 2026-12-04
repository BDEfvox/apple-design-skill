export function Bad() {
  return (
    <div style={{ fontSize: 10, outline: 'none' }}> {/* expect: WB001, WB003 */}
      <div style={{ backdropFilter: 'blur(8px)' }} /> {/* expect: WB004, WB005 */}
      <div style={{ transition: 'all 0.3s', color: '#007AFF' }} /> {/* expect: WB006, WB008 */}
    </div>
  );
}

export const card = {
  borderRadius: 16, // expect: WB015
};

export const viewport = {
  userScalable: false, // expect: WB002
};
