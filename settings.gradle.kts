// Usta Kebapçı — kebapçı işletme oyunu. Kotlin Multiplatform (Android + iOS).
// Oyunun kendisi paylasilan/oyun içindeki HTML5 canvas; Kotlin kabuğu her iki platformda tam ekran açar.
pluginManagement {
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories { google(); mavenCentral() }
}
rootProject.name = "UstaKebapci"
include(":composeApp")
