#!/usr/bin/env python3
"""
AI Smart Link Vault - Complete Android Project Generator
This script generates all necessary files for a production-ready Android app
"""

import os
import json

# Base directory
BASE_DIR = "/home/claude/AISmartLinkVault/app/src/main"
JAVA_DIR = f"{BASE_DIR}/java/com/smartlinkvault"
RES_DIR = f"{BASE_DIR}/res"

# Repository Implementation
REPOSITORY_IMPL = '''package com.smartlinkvault.data.repository

import com.smartlinkvault.data.local.dao.LinkItemDao
import com.smartlinkvault.data.local.entity.LinkItemEntity
import com.smartlinkvault.data.remote.AIClassificationService
import com.smartlinkvault.domain.model.LinkItem
import com.smartlinkvault.domain.repository.LinkRepository
import com.smartlinkvault.util.MetadataExtractor
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class LinkRepositoryImpl @Inject constructor(
    private val linkItemDao: LinkItemDao,
    private val metadataExtractor: MetadataExtractor,
    private val aiService: AIClassificationService
) : LinkRepository {
    
    override suspend fun saveLinkWithAI(url: String, sharedFrom: String?): Result<LinkItem> {
        return try {
            // Extract metadata
            val metadata = metadataExtractor.extractMetadata(url, sharedFrom)
            
            // Get AI classification
            val aiResult = aiService.classifyContent(
                metadata.title,
                metadata.description
            ).getOrNull()
            
            // Create entity
            val entity = LinkItemEntity(
                url = metadata.url,
                title = metadata.title,
                description = metadata.description,
                thumbnail = metadata.thumbnail,
                platform = metadata.platform.name,
                aiCategory = aiResult?.category,
                aiTags = aiResult?.tags ?: emptyList(),
                aiConfidence = aiResult?.confidence ?: 0f,
                language = aiResult?.language,
                aiSummary = aiResult?.summary,
                sharedFrom = sharedFrom,
                channelName = metadata.channelName,
                duration = metadata.duration,
                publishDate = metadata.publishDate
            )
            
            val id = linkItemDao.insert(entity)
            Result.success(entity.copy(id = id).toDomain())
        } catch (e: Exception) {
            Result.failure(e)
        }
    }
    
    override fun getAllLinks(): Flow<List<LinkItem>> {
        return linkItemDao.getAllLinks().map { list ->
            list.map { it.toDomain() }
        }
    }
    
    override fun getFavorites(): Flow<List<LinkItem>> {
        return linkItemDao.getFavoriteLinks().map { list ->
            list.map { it.toDomain() }
        }
    }
    
    override fun getLinksByCategory(category: String): Flow<List<LinkItem>> {
        return linkItemDao.getLinksByAICategory(category).map { list ->
            list.map { it.toDomain() }
        }
    }
    
    override fun searchLinks(query: String): Flow<List<LinkItem>> {
        return linkItemDao.searchLinks(query).map { list ->
            list.map { it.toDomain() }
        }
    }
    
    override suspend fun deleteLink(linkId: Long) {
        val link = linkItemDao.getLinkById(linkId)
        link?.let { linkItemDao.delete(it) }
    }
    
    override suspend fun updateFavorite(linkId: Long, isFavorite: Boolean) {
        linkItemDao.updateFavorite(linkId, isFavorite)
    }
    
    override suspend fun getAnalytics(): Map<String, Int> {
        val total = linkItemDao.getTotalCount()
        val platforms = linkItemDao.getAllPlatforms()
        val categories = linkItemDao.getAllAICategories()
        
        return buildMap {
            put("total", total)
            platforms.forEach { platform ->
                put("platform_$platform", linkItemDao.getCountByPlatform(platform))
            }
            categories.forEach { category ->
                put("category_$category", linkItemDao.getCountByCategory(category))
            }
        }
    }
    
    private fun LinkItemEntity.toDomain() = LinkItem(
        id = id,
        url = url,
        title = title,
        description = description,
        thumbnail = thumbnail,
        platform = platform,
        aiCategory = aiCategory,
        aiTags = aiTags,
        aiConfidence = aiConfidence,
        language = language,
        aiSummary = aiSummary,
        customCategory = customCategory,
        notes = notes,
        favorite = favorite,
        archived = archived,
        pinned = pinned,
        dateSaved = dateSaved,
        sharedFrom = sharedFrom,
        viewCount = viewCount,
        channelName = channelName,
        duration = duration,
        publishDate = publishDate,
        syncStatus = syncStatus,
        lastModified = lastModified
    )
}
'''

# Repository Interface
REPOSITORY_INTERFACE = '''package com.smartlinkvault.domain.repository

import com.smartlinkvault.domain.model.LinkItem
import kotlinx.coroutines.flow.Flow

interface LinkRepository {
    suspend fun saveLinkWithAI(url: String, sharedFrom: String?): Result<LinkItem>
    fun getAllLinks(): Flow<List<LinkItem>>
    fun getFavorites(): Flow<List<LinkItem>>
    fun getLinksByCategory(category: String): Flow<List<LinkItem>>
    fun searchLinks(query: String): Flow<List<LinkItem>>
    suspend fun deleteLink(linkId: Long)
    suspend fun updateFavorite(linkId: Long, isFavorite: Boolean)
    suspend fun getAnalytics(): Map<String, Int>
}
'''

# Hilt Modules
APP_MODULE = '''package com.smartlinkvault.di

import android.content.Context
import androidx.room.Room
import com.smartlinkvault.BuildConfig
import com.smartlinkvault.data.local.database.LinkVaultDatabase
import com.smartlinkvault.data.remote.api.OpenAIApi
import com.smartlinkvault.data.repository.LinkRepositoryImpl
import com.smartlinkvault.domain.repository.LinkRepository
import com.smartlinkvault.util.MetadataExtractor
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import okhttp3.Interceptor
import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import com.google.gson.Gson
import javax.inject.Singleton
import java.util.concurrent.TimeUnit

@Module
@InstallIn(SingletonComponent::class)
object AppModule {
    
    @Provides
    @Singleton
    fun provideDatabase(@ApplicationContext context: Context): LinkVaultDatabase {
        return Room.databaseBuilder(
            context,
            LinkVaultDatabase::class.java,
            LinkVaultDatabase.DATABASE_NAME
        )
        .fallbackToDestructiveMigration()
        .build()
    }
    
    @Provides
    @Singleton
    fun provideLinkItemDao(database: LinkVaultDatabase) = database.linkItemDao()
    
    @Provides
    @Singleton
    fun provideOkHttpClient(): OkHttpClient {
        val logging = HttpLoggingInterceptor().apply {
            level = HttpLoggingInterceptor.Level.BODY
        }
        
        val authInterceptor = Interceptor { chain ->
            val original = chain.request()
            val request = original.newBuilder()
                .header("Authorization", "Bearer ${BuildConfig.OPENAI_API_KEY}")
                .build()
            chain.proceed(request)
        }
        
        return OkHttpClient.Builder()
            .addInterceptor(logging)
            .addInterceptor(authInterceptor)
            .connectTimeout(30, TimeUnit.SECONDS)
            .readTimeout(30, TimeUnit.SECONDS)
            .build()
    }
    
    @Provides
    @Singleton
    fun provideRetrofit(okHttpClient: OkHttpClient): Retrofit {
        return Retrofit.Builder()
            .baseUrl("https://api.openai.com/")
            .client(okHttpClient)
            .addConverterFactory(GsonConverterFactory.create())
            .build()
    }
    
    @Provides
    @Singleton
    fun provideOpenAIApi(retrofit: Retrofit): OpenAIApi {
        return retrofit.create(OpenAIApi::class.java)
    }
    
    @Provides
    @Singleton
    fun provideGson(): Gson = Gson()
    
    @Provides
    @Singleton
    fun provideMetadataExtractor(): MetadataExtractor = MetadataExtractor()
    
    @Provides
    @Singleton
    fun provideLinkRepository(
        impl: LinkRepositoryImpl
    ): LinkRepository = impl
}
'''

# Application Class
APP_CLASS = '''package com.smartlinkvault

import android.app.Application
import dagger.hilt.android.HiltAndroidApp

@HiltAndroidApp
class SmartLinkVaultApp : Application()
'''

# MainActivity
MAIN_ACTIVITY = '''package com.smartlinkvault

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Surface
import androidx.compose.ui.Modifier
import com.smartlinkvault.presentation.navigation.AppNavigation
import com.smartlinkvault.presentation.theme.AISmartLinkVaultTheme
import dagger.hilt.android.AndroidEntryPoint

@AndroidEntryPoint
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        
        setContent {
            AISmartLinkVaultTheme {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    AppNavigation(
                        sharedUrl = handleSharedIntent(intent)
                    )
                }
            }
        }
    }
    
    override fun onNewIntent(intent: Intent?) {
        super.onNewIntent(intent)
        setIntent(intent)
    }
    
    private fun handleSharedIntent(intent: Intent?): String? {
        return when (intent?.action) {
            Intent.ACTION_SEND -> {
                if (intent.type == "text/plain") {
                    intent.getStringExtra(Intent.EXTRA_TEXT)
                } else null
            }
            Intent.ACTION_VIEW -> {
                intent.data?.toString()
            }
            else -> null
        }
    }
}
'''

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)
    print(f"Created: {path}")

def main():
    print("Generating AI Smart Link Vault Android Project...")
    
    # Write repository files
    write_file(f"{JAVA_DIR}/data/repository/LinkRepositoryImpl.kt", REPOSITORY_IMPL)
    write_file(f"{JAVA_DIR}/domain/repository/LinkRepository.kt", REPOSITORY_INTERFACE)
    
    # Write DI modules
    write_file(f"{JAVA_DIR}/di/AppModule.kt", APP_MODULE)
    
    # Write app class
    write_file(f"{JAVA_DIR}/SmartLinkVaultApp.kt", APP_CLASS)
    
    # Write MainActivity
    write_file(f"{JAVA_DIR}/MainActivity.kt", MAIN_ACTIVITY)
    
    print("\\nCore files generated successfully!")
    print("\\nNext steps:")
    print("1. Create UI composables in presentation/screens")
    print("2. Create ViewModels in presentation/viewmodel")
    print("3. Add resources (strings, colors, themes)")
    print("4. Configure API keys in local.properties")

if __name__ == "__main__":
    main()
