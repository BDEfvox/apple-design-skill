import SwiftUI

struct RootView: View {
    var body: some View {
        TabView {
            NavigationView { SettingsView() }
                .tabItem { Label("Settings", systemImage: "gear") }
            Text("Compose")
                .onTapGesture { NotificationCenter.default.post(name: .init("compose"), object: nil) }
                .tabItem { Label("New", systemImage: "plus.circle.fill") }
        }
        .preferredColorScheme(.light)
    }
}

struct SettingsView: View {
    @State private var notifications = true
    @State private var syncOverCellular = false
    let rows = ["Account", "Privacy", "Storage", "Appearance", "About"]

    var body: some View {
        List {
            Section {
                ForEach(rows, id: \.self) { row in
                    HStack {
                        Text(row)
                            .font(.system(size: 15))
                            .foregroundColor(Color(red: 0.55, green: 0.55, blue: 0.58))
                        Spacer()
                        Image(systemName: "chevron.right")
                    }
                    .padding(.vertical, 6)
                    .glassEffect()
                    .onTapGesture { open(row) }
                }
            }
            Section {
                Toggle("Notifications", isOn: $notifications)
                Toggle("Sync over cellular", isOn: $syncOverCellular)
            }
            Section {
                Button(action: signOut) {
                    Image(systemName: "rectangle.portrait.and.arrow.right")
                        .frame(width: 30, height: 30)
                }
                .buttonStyle(.borderedProminent)
                .tint(.red)
            }
        }
        .navigationTitle("Settings")
        .toolbarBackground(Color(red: 0.1, green: 0.3, blue: 0.9), for: .navigationBar)
        .toolbarBackground(.visible, for: .navigationBar)
        .frame(width: UIScreen.main.bounds.width)
    }

    func open(_ row: String) {}
    func signOut() {}
}
