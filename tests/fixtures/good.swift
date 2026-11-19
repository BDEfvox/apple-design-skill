import SwiftUI

struct GoodView: View {
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @ScaledMetric private var iconSize = 24.0
    @State private var spin = false

    var body: some View {
        NavigationStack {
            VStack {
                Text("Hello")
                    .font(.body)
                    .foregroundStyle(.secondary)
                Text("Scaled")
                    .font(.custom("Avenir", size: 14, relativeTo: .body))
                    .font(.system(size: iconSize))

                Button("Add Item", systemImage: "plus", action: add)

                Button(action: add) {
                    Image(systemName: "gear")
                }
                .accessibilityLabel("Settings")
                .frame(width: 44, height: 44)

                Button {
                    add()
                } label: {
                    Image(systemName: "star")
                        .frame(width: 24, height: 24)
                }
                .accessibilityLabel("Favorite")
                .frame(minWidth: 44, minHeight: 44)

                Button(action: add) {
                    Label("Done", systemImage: "checkmark")
                }

                Circle()
                    .rotationEffect(.degrees(spin ? 360 : 0))
                    .animation(reduceMotion ? nil : .linear(duration: 2).repeatForever(autoreverses: false), value: spin)
            }
            .toolbarBackground(.hidden, for: .navigationBar)
            .background(Color(.systemBackground))
            .glassEffect()
        }
    }

    func add() {}
}
